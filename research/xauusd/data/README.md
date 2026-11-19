# XAUUSD Research Data

This directory contains reproducible data-acquisition tooling and documentation for XAUUSD research.

## Source-data policy

- MT5 historical data is retrieved locally from the user's authorised MetaTrader 5 terminal.
- Raw CSV exports, metadata sidecars, validation reports, logs, and derived datasets are local research artifacts. They must not be committed to Git.
- Git tracks scripts, dependency declarations, and documentation only.
- Never commit terminal credentials, account login identifiers, passwords, or exported terminal configuration.

## MT5 pipeline

See [MT5 acquisition pipeline](mt5/README.md) for Windows setup, diagnostics, export, and non-mutating validation instructions.

The currently investigated earliest sustained M5 sequence is **2021-07-02 10:10:00 UTC**. This is a provisional boundary, not a certification that every subsequent record is clean. The validation report must be reviewed before using the dataset for research.

## Historical data-quality audit

- [Historical gap audit progress](HISTORICAL_GAP_AUDIT_PROGRESS.md) records the selected priority-gap investigations and remaining audit scope.
- [Weekend closure and reopening audit](WEEKEND_CLOSURE_AUDIT.md) consolidates the 249 Friday-to-Sunday interval-family investigation, reopening-candle screening, range flags, and the 2021-08-08 candle-level anomaly.
- [Priority batch evidence](HISTORICAL_GAP_AUDIT_BATCH_2025-04_TO_2026-04.md) records the April 2025–April 2026 priority-gap batch.

These documents preserve evidence and limitations; they do not approve the full dataset for strategy research. Raw market data and generated local evidence files remain outside Git.
