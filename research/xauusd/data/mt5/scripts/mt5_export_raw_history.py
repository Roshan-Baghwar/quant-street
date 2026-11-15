"""Export raw XAUUSD M5 bars from an already-running MT5 demo terminal."""

from __future__ import annotations

import argparse
import json
import platform
import sys
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

import MetaTrader5 as mt5
import pandas as pd


DEFAULT_START_UTC = "2021-07-02T10:10:00Z"
DEFAULT_REQUESTED_BARS = 500_000
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parents[1] / "output"


def package_version(name: str) -> str:
    try:
        return version(name)
    except PackageNotFoundError:
        return "unknown"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Export raw Exness XAUUSD M5 history from the connected MT5 terminal."
    )
    parser.add_argument(
        "--start-utc",
        default=DEFAULT_START_UTC,
        help=f"Inclusive UTC start boundary (default: {DEFAULT_START_UTC}).",
    )
    parser.add_argument(
        "--bars",
        type=int,
        default=DEFAULT_REQUESTED_BARS,
        help=f"Maximum number of most-recent bars to request (default: {DEFAULT_REQUESTED_BARS}).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help=f"Local output directory (default: {DEFAULT_OUTPUT_DIR}).",
    )
    parser.add_argument(
        "--allow-non-demo",
        action="store_true",
        help="Allow export from a non-demo account. Use only if explicitly intended.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if args.bars <= 0:
        print("--bars must be a positive integer.")
        return 2

    try:
        start_utc = pd.Timestamp(args.start_utc)
        if start_utc.tzinfo is None:
            raise ValueError("Timestamp must include a timezone, preferably Z.")
        start_utc = start_utc.tz_convert("UTC")
    except (TypeError, ValueError) as exc:
        print(f"Invalid --start-utc value: {exc}")
        return 2

    if not mt5.initialize():
        print(f"MT5 initialization failed: {mt5.last_error()}")
        return 1

    try:
        terminal = mt5.terminal_info()
        account = mt5.account_info()

        if terminal is None or account is None:
            print("Could not read terminal/account information:", mt5.last_error())
            return 1

        if not terminal.connected:
            print("MT5 terminal is not connected to its trade server.")
            return 1

        trade_modes = {
            mt5.ACCOUNT_TRADE_MODE_DEMO: "DEMO",
            mt5.ACCOUNT_TRADE_MODE_CONTEST: "CONTEST",
            mt5.ACCOUNT_TRADE_MODE_REAL: "REAL",
        }
        trade_mode = trade_modes.get(account.trade_mode, f"UNKNOWN({account.trade_mode})")

        if "exness" not in str(account.server).lower():
            print(f"Refusing export: connected server does not identify as Exness ({account.server}).")
            return 1

        if account.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO and not args.allow_non_demo:
            print(f"Refusing export from {trade_mode} account. Use a demo account.")
            print("If a non-demo export is explicitly intended, pass --allow-non-demo.")
            return 1

        symbol_name = "XAUUSD"
        if not mt5.symbol_select(symbol_name, True):
            print(f"Could not select {symbol_name}:", mt5.last_error())
            return 1

        symbol = mt5.symbol_info(symbol_name)
        if symbol is None:
            print(f"Could not inspect {symbol_name}:", mt5.last_error())
            return 1

        print(f"Requesting up to {args.bars:,} {symbol_name} M5 bars...")
        rates = mt5.copy_rates_from_pos(
            symbol_name,
            mt5.TIMEFRAME_M5,
            0,
            args.bars,
        )

        if rates is None:
            print("History retrieval failed:", mt5.last_error())
            return 1

        if len(rates) == 0:
            print("MT5 returned no historical bars.")
            return 1

        df = pd.DataFrame(rates)
        if "time" not in df.columns:
            print("MT5 response has no time field; export aborted.")
            return 1

        df["time_utc"] = pd.to_datetime(df["time"], unit="s", utc=True)
        returned_count = len(df)

        # Retain only the configured provisional M5 research window.
        df = df.loc[df["time_utc"] >= start_utc].copy()
        df = df.sort_values("time_utc").reset_index(drop=True)

        if df.empty:
            print("No records remain after applying the UTC start boundary.")
            return 1

        if df["time_utc"].duplicated().any():
            duplicates = int(df["time_utc"].duplicated(keep=False).sum())
            print(f"Duplicate timestamps detected ({duplicates} rows); export aborted.")
            return 1

        args.output_dir.mkdir(parents=True, exist_ok=True)
        csv_path = args.output_dir / "XAUUSD_M5_Exness_raw.csv"
        metadata_path = args.output_dir / "XAUUSD_M5_Exness_raw.metadata.json"

        df.to_csv(csv_path, index=False)

        metadata = {
            "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
            "terminal_name": terminal.name,
            "terminal_company": terminal.company,
            "terminal_build": terminal.build,
            "server": account.server,
            "account_trade_mode": trade_mode,
            "account_currency": account.currency,
            "symbol": symbol_name,
            "symbol_description": symbol.description,
            "timeframe": "M5",
            "timeframe_constant": int(mt5.TIMEFRAME_M5),
            "requested_bar_limit": args.bars,
            "mt5_rows_returned_before_boundary": returned_count,
            "rows_exported": len(df),
            "start_boundary_utc_inclusive": start_utc.isoformat(),
            "first_exported_bar_utc": df["time_utc"].iloc[0].isoformat(),
            "last_exported_bar_utc": df["time_utc"].iloc[-1].isoformat(),
            "columns": list(df.columns),
            "symbol_spec_observed": {
                "digits": symbol.digits,
                "point": symbol.point,
                "tick_size": symbol.trade_tick_size,
                "contract_size": symbol.trade_contract_size,
                "volume_min": symbol.volume_min,
                "volume_step": symbol.volume_step,
            },
            "python_version": platform.python_version(),
            "metatrader5_package_version": package_version("MetaTrader5"),
            "pandas_version": pd.__version__,
            "script": Path(__file__).name,
            "notes": [
                "Raw MT5 fields are preserved; time_utc is an additional UTC-readable timestamp.",
                "The requested bar limit may exceed available terminal history.",
                "The configured start boundary is provisional and must be checked with the validation script.",
                "No gaps are filled and no bars are resampled or interpolated.",
            ],
            "csv_file": csv_path.name,
        }

        metadata_path.write_text(
            json.dumps(metadata, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

        print("\n--- EXPORT SUMMARY ---")
        print("Server:", account.server)
        print("Account mode:", trade_mode)
        print("Symbol:", symbol_name)
        print("Timeframe: M5")
        print("Rows returned before boundary:", returned_count)
        print("Rows exported:", len(df))
        print("First bar UTC:", df["time_utc"].iloc[0])
        print("Last bar UTC:", df["time_utc"].iloc[-1])
        print("CSV:", csv_path.resolve())
        print("Metadata:", metadata_path.resolve())
        print("\nNext: run mt5_validate_export.py against this CSV.")
        return 0
    finally:
        mt5.shutdown()


if __name__ == "__main__":
    raise SystemExit(main())
