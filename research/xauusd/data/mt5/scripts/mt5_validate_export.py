"""Audit an exported MT5 CSV without changing its contents."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd


DEFAULT_START_UTC = "2021-07-02T10:10:00Z"
REQUIRED_PRICE_COLUMNS = ["open", "high", "low", "close"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate an XAUUSD M5 CSV export without modifying it."
    )
    parser.add_argument("csv_file", type=Path, help="Path to the raw MT5 CSV.")
    parser.add_argument(
        "--start-utc",
        default=DEFAULT_START_UTC,
        help=f"Expected inclusive UTC start boundary (default: {DEFAULT_START_UTC}).",
    )
    parser.add_argument(
        "--consecutive-intervals",
        type=int,
        default=100,
        help="Intervals required to identify a sustained M5 sequence (default: 100).",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=None,
        help="Optional JSON report path (default: alongside CSV with .validation.json suffix).",
    )
    return parser.parse_args()


def first_sustained_m5_sequence(
    timestamps: pd.Series, required_intervals: int
) -> dict | None:
    run_start: int | None = None
    run_length = 0

    for index in range(1, len(timestamps)):
        interval = timestamps.iloc[index] - timestamps.iloc[index - 1]
        if interval == pd.Timedelta(minutes=5):
            if run_start is None:
                run_start = index - 1
                run_length = 1
            else:
                run_length += 1

            if run_length >= required_intervals:
                return {
                    "start_row_index": run_start,
                    "end_row_index": index,
                    "interval_count": run_length,
                    "start_utc": timestamps.iloc[run_start].isoformat(),
                    "end_utc": timestamps.iloc[index].isoformat(),
                }
        else:
            run_start = None
            run_length = 0

    return None


def main() -> int:
    args = parse_args()

    if args.consecutive_intervals <= 0:
        print("--consecutive-intervals must be positive.")
        return 2

    if not args.csv_file.is_file():
        print(f"CSV file not found: {args.csv_file}")
        return 2

    try:
        expected_start = pd.Timestamp(args.start_utc)
        if expected_start.tzinfo is None:
            raise ValueError("Expected start must include a timezone.")
        expected_start = expected_start.tz_convert("UTC")
    except (TypeError, ValueError) as exc:
        print(f"Invalid --start-utc value: {exc}")
        return 2

    df = pd.read_csv(args.csv_file)
    errors: list[str] = []
    warnings: list[str] = []

    if df.empty:
        errors.append("CSV contains no rows.")
        timestamps = pd.Series(dtype="datetime64[ns, UTC]")
    elif "time_utc" in df.columns:
        timestamps = pd.to_datetime(df["time_utc"], utc=True, errors="coerce")
    elif "time" in df.columns:
        timestamps = pd.to_datetime(df["time"], unit="s", utc=True, errors="coerce")
    else:
        timestamps = pd.Series([pd.NaT] * len(df), dtype="datetime64[ns, UTC]")
        errors.append("CSV has neither time_utc nor MT5 Unix time column.")

    invalid_timestamps = int(timestamps.isna().sum())
    if invalid_timestamps:
        errors.append(f"{invalid_timestamps} rows have missing/invalid timestamps.")

    valid_timestamps = timestamps.dropna()
    duplicate_count = int(valid_timestamps.duplicated(keep=False).sum())
    if duplicate_count:
        errors.append(f"{duplicate_count} rows participate in duplicate timestamps.")

    ordered = bool(valid_timestamps.is_monotonic_increasing)
    if not ordered:
        errors.append("Timestamps are not in chronological order.")

    missing_columns = [column for column in REQUIRED_PRICE_COLUMNS if column not in df.columns]
    if missing_columns:
        errors.append(f"Missing required OHLC columns: {missing_columns}")

    invalid_ohlc_rows = 0
    non_finite_price_rows = 0
    missing_price_rows = 0

    if not missing_columns:
        prices = df[REQUIRED_PRICE_COLUMNS].apply(pd.to_numeric, errors="coerce")
        missing_price_rows = int(prices.isna().any(axis=1).sum())
        finite_mask = np.isfinite(prices.to_numpy(dtype=float)).all(axis=1)
        non_finite_price_rows = int((~finite_mask).sum())

        invalid_mask = (
            (prices["low"] > prices["high"])
            | (prices["low"] > prices["open"])
            | (prices["low"] > prices["close"])
            | (prices["high"] < prices["open"])
            | (prices["high"] < prices["close"])
        )
        invalid_ohlc_rows = int(invalid_mask.fillna(False).sum())

        if missing_price_rows:
            errors.append(f"{missing_price_rows} rows have missing/non-numeric OHLC values.")
        if non_finite_price_rows:
            errors.append(f"{non_finite_price_rows} rows have non-finite OHLC values.")
        if invalid_ohlc_rows:
            errors.append(f"{invalid_ohlc_rows} rows violate OHLC high/low consistency.")

    intervals = valid_timestamps.diff().dropna()
    interval_counts = intervals.value_counts()
    five_minute_count = int((intervals == pd.Timedelta(minutes=5)).sum())
    non_five_minute_count = int((intervals != pd.Timedelta(minutes=5)).sum())

    if non_five_minute_count:
        warnings.append(
            f"{non_five_minute_count} adjacent timestamp intervals are not exactly five minutes; "
            "classify closures and missing-data gaps before research."
        )

    zero_tick_volume_count = None
    if "tick_volume" in df.columns:
        tick_volume = pd.to_numeric(df["tick_volume"], errors="coerce")
        zero_tick_volume_count = int((tick_volume == 0).sum())
        if zero_tick_volume_count:
            warnings.append(
                f"{zero_tick_volume_count} rows have zero tick_volume; inspect rather than deleting."
            )

    sequence = first_sustained_m5_sequence(
        valid_timestamps.reset_index(drop=True), args.consecutive_intervals
    )

    first_timestamp = valid_timestamps.iloc[0].isoformat() if len(valid_timestamps) else None
    last_timestamp = valid_timestamps.iloc[-1].isoformat() if len(valid_timestamps) else None
    boundary_match = (
        sequence is not None
        and pd.Timestamp(sequence["start_utc"]) == expected_start
    )

    if sequence is None:
        warnings.append(
            f"No sustained M5 sequence of {args.consecutive_intervals} intervals found."
        )
    elif not boundary_match:
        warnings.append(
            "The first sustained M5 sequence does not begin at the configured start boundary. "
            "Review the boundary; do not change it automatically."
        )

    if len(valid_timestamps) and valid_timestamps.iloc[0] != expected_start:
        warnings.append(
            "The first exported timestamp differs from the configured boundary."
        )

    report = {
        "audited_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_csv": str(args.csv_file.resolve()),
        "row_count": len(df),
        "first_timestamp_utc": first_timestamp,
        "last_timestamp_utc": last_timestamp,
        "expected_start_boundary_utc": expected_start.isoformat(),
        "timestamps": {
            "invalid_count": invalid_timestamps,
            "duplicate_participating_rows": duplicate_count,
            "chronologically_ordered": ordered,
        },
        "ohlc": {
            "missing_or_non_numeric_rows": missing_price_rows,
            "non_finite_rows": non_finite_price_rows,
            "invalid_high_low_rows": invalid_ohlc_rows,
        },
        "intervals": {
            "adjacent_interval_count": len(intervals),
            "exact_five_minute_intervals": five_minute_count,
            "non_five_minute_intervals": non_five_minute_count,
            "most_common_intervals": [
                {"interval": str(interval), "count": int(count)}
                for interval, count in interval_counts.head(20).items()
            ],
        },
        "tick_volume": {
            "zero_count": zero_tick_volume_count,
        },
        "first_sustained_m5_sequence": sequence,
        "configured_boundary_matches_first_sustained_sequence": boundary_match,
        "errors": errors,
        "warnings": warnings,
        "raw_file_modified": False,
    }

    report["status"] = "FAIL" if errors else ("REVIEW_REQUIRED" if warnings else "PASS")

    report_path = args.report or args.csv_file.with_suffix(".validation.json")
    report_path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print("--- DATASET AUDIT ---")
    print("Rows:", report["row_count"])
    print("First timestamp UTC:", first_timestamp)
    print("Last timestamp UTC:", last_timestamp)
    print("Exact five-minute intervals:", five_minute_count)
    print("Non-five-minute intervals:", non_five_minute_count)
    print("Duplicate rows:", duplicate_count)
    print("Invalid OHLC rows:", invalid_ohlc_rows)
    print("First sustained M5 sequence:", sequence)
    print("Status:", report["status"])

    if errors:
        print("\nErrors:")
        for item in errors:
            print("-", item)
    if warnings:
        print("\nWarnings:")
        for item in warnings:
            print("-", item)

    print("\nReport:", report_path.resolve())
    print("The source CSV was not modified.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
