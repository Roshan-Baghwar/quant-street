# XAUUSD Research Data

This directory contains reproducible data-acquisition tooling and documentation for XAUUSD research.

## Current approved research dataset

The original local Exness MT5 XAUUSD M5 export is approved for **controlled historical research and backtester development only**, under [Issue #16](https://github.com/Roshan-Baghwar/quant-street/issues/16).

- Dataset version: `xauusd-m5-exness-v1`
- Source file: `XAUUSD_M5_Exness_raw.csv` (local only; not committed)
- SHA-256: `134a27660b097988a2cbae9b2ee65bb7a5ea79fddd0f4a0511f0fae15639fdf2`
- Rows: 380,485
- Coverage: 2021-07-02 10:10:00 UTC to 2026-11-13 21:55:00 UTC

See the [Research Dataset v1 manifest](RESEARCH_DATASET_V1.md) for the mandatory provenance and handling contract, and the [audit closure report](AUDIT_CLOSURE_REPORT_2026-11-21.md) for evidence and limitations.

## Source-data policy

- MT5 historical data is retrieved locally from the user's authorised MetaTrader 5 terminal.
- Raw CSV exports, metadata sidecars, validation reports, logs, and derived datasets are local research artifacts. They must not be committed to Git.
- Git tracks scripts, dependency declarations, and documentation only.
- Never commit terminal credentials, account login identifiers, passwords, or exported terminal configuration.
- The approved raw source is immutable. Do not edit, append, fill, interpolate, resample, deduplicate, silently discard, or replace its candles.
- Every experiment must record the exact dataset version and SHA-256, plus explicit gap and anomaly handling.

## MT5 pipeline

See [MT5 acquisition pipeline](mt5/README.md) for Windows setup, diagnostics, export, and non-mutating validation instructions.

The operational start of this dataset's first sustained M5 sequence is **2021-07-02 10:10:00 UTC**. Earlier records returned by the inspected terminal were daily/hourly-resolution records, not M5 observations, and are not part of v1.

## Historical data-quality evidence

- [Audit closure report](AUDIT_CLOSURE_REPORT_2026-11-21.md) — approved research scope, immutable source identity, structural checks, aggregate gap reconciliation, anomaly, and handling policy.
- [Research Dataset v1 manifest](RESEARCH_DATASET_V1.md) — experiment provenance and data-handling requirements.
- [Historical gap audit progress](HISTORICAL_GAP_AUDIT_PROGRESS.md) — selected priority-gap investigations.
- [Weekend closure and reopening audit](WEEKEND_CLOSURE_AUDIT.md) — 249 Friday-to-Sunday interval families, reopening-candle screening, and the 2021-08-08 anomaly.
- [Priority batch evidence](HISTORICAL_GAP_AUDIT_BATCH_2025-04_TO_2026-04.md) — detailed evidence for the April 2025–April 2026 priority-gap batch.
- [2026-11-21 continuation checkpoint](AUDIT_CONTINUATION_CHECKPOINT_2026-11-21.md) — preserves the earlier audit checkpoint and investigation state.

The historical cause of every irregular interval is not certified. A research approval does not turn `UNVERIFIED` intervals into confirmed scheduled closures. See the manifest for experiment-level handling requirements.

## Research boundary

This dataset approval does not authorise demo forward-testing or live trading. Those are separate stages requiring separate readiness reviews and explicit approval.
