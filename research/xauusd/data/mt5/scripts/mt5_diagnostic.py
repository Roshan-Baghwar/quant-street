"""Inspect the connected MT5 terminal and XAUUSD symbol without exposing IDs."""

from __future__ import annotations

import sys

import MetaTrader5 as mt5
import pandas as pd


def main() -> int:
    if not mt5.initialize():
        print(f"MT5 initialization failed: {mt5.last_error()}")
        return 1

    try:
        terminal = mt5.terminal_info()
        account = mt5.account_info()

        print("--- PYTHON ---")
        print("Python:", sys.version.split()[0])
        print("MetaTrader5 package:", getattr(mt5, "__version__", "unknown"))
        print("pandas:", pd.__version__)

        print("\n--- TERMINAL ---")
        if terminal is None:
            print("Terminal information unavailable:", mt5.last_error())
            return 1

        print("Name:", terminal.name)
        print("Company:", terminal.company)
        print("Connected:", terminal.connected)
        print("Terminal build:", terminal.build)

        print("\n--- ACCOUNT (sensitive identifiers omitted) ---")
        if account is None:
            print("Account information unavailable:", mt5.last_error())
            return 1

        trade_modes = {
            mt5.ACCOUNT_TRADE_MODE_DEMO: "DEMO",
            mt5.ACCOUNT_TRADE_MODE_CONTEST: "CONTEST",
            mt5.ACCOUNT_TRADE_MODE_REAL: "REAL",
        }
        print("Server:", account.server)
        print("Trade mode:", trade_modes.get(account.trade_mode, str(account.trade_mode)))
        print("Currency:", account.currency)
        print("Balance:", account.balance)

        print("\n--- XAUUSD SYMBOL ---")
        symbol = mt5.symbol_info("XAUUSD")
        if symbol is None:
            print("XAUUSD unavailable:", mt5.last_error())
            return 1

        print("Name:", symbol.name)
        print("Description:", symbol.description)
        print("Visible:", symbol.visible)
        print("Digits:", symbol.digits)
        print("Point:", symbol.point)
        print("Tick size:", symbol.trade_tick_size)
        print("Contract size:", symbol.trade_contract_size)
        print("Minimum volume:", symbol.volume_min)
        print("Selected:", mt5.symbol_select("XAUUSD", True))

        print("\n--- RECENT M5 SAMPLE ---")
        rates = mt5.copy_rates_from_pos("XAUUSD", mt5.TIMEFRAME_M5, 0, 10)
        if rates is None:
            print("M5 retrieval failed:", mt5.last_error())
            return 1

        sample = pd.DataFrame(rates)
        if sample.empty:
            print("No M5 records returned.")
            return 1

        sample["time_utc"] = pd.to_datetime(sample["time"], unit="s", utc=True)
        print(sample[["time_utc", "open", "high", "low", "close"]].to_string(index=False))
        print("\nCheck that adjacent records have five-minute intervals.")
        return 0
    finally:
        mt5.shutdown()


if __name__ == "__main__":
    raise SystemExit(main())
