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
