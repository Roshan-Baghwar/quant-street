# Exness MT5 XAUUSD M5 Data Pipeline

This folder contains reusable Python scripts for inspecting an already-running MetaTrader 5 terminal, exporting XAUUSD M5 history, and auditing the resulting CSV.

**This is data acquisition only.** It does not calculate EMA/ATR indicators, generate strategy signals, backtest, optimise, or place trades.

## 1. Prerequisites

- Windows 10/11.
- MetaTrader 5 desktop terminal installed.
- User has manually logged in to the intended Exness **demo** account.
- The terminal is connected to the broker server and has the XAUUSD symbol.
- Python 3.14.x (the initial environment was Python 3.14.10).
- Internet access for installing Python packages and MT5 terminal access to the broker's history.

The Python MetaTrader5 package communicates with a locally installed/running MT5 terminal. This workflow does not store credentials or log in to an account on the user's behalf.

## 2. Set up the environment

Open Command Prompt in this directory (or use the equivalent path in your clone):

```bat
py -3.14 -m venv .venv
.venv\\Scripts\\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The dependency versions are pinned to the versions observed working in the initial Windows environment:
- MetaTrader5 5.0.6231
- pandas 3.1.1

If a future Python/MT5 package combination requires different versions, test it and update this file deliberately.

## 3. Start MT5 and verify the environment

1. Open the Exness MT5 desktop terminal.
2. Manually log in to the intended demo account.
3. Wait until the terminal reports a connection.
4. Keep the terminal open.
5. In Command Prompt, run:

```bat
python scripts\\mt5_diagnostic.py
```

The diagnostic prints terminal name/company/build, server, account trade mode, currency, balance, XAUUSD symbol specifications, and a small recent M5 sample. It deliberately omits account login IDs and credentials.

Check that:
- The server is the intended Exness demo server.
- Account trade mode is DEMO.
- The symbol is XAUUSD, not XAUUSD247.
- The recent sample has five-minute timestamp spacing.

The exporter refuses non-demo accounts by default. Do not use --allow-non-demo unless a non-demo export is explicitly intended and separately approved.

## 4. Export raw history

Run:

```bat
python scripts\\mt5_export_raw_history.py
```

Default settings:
- Symbol: XAUUSD
- Timeframe: MT5 TIMEFRAME_M5
- Requested maximum: 500,000 most-recent bars
- Inclusive provisional UTC start boundary: 2021-07-02T10:10:00Z
- Output directory: research\\xauusd\\data\\mt5\\output\\

The output directory contains:
- XAUUSD_M5_Exness_raw.csv
- XAUUSD_M5_Exness_raw.metadata.json

The CSV retains the MT5 fields returned by the terminal and adds a readable time_utc column. The metadata sidecar records retrieval time, terminal/server information, account trade mode (not account login), symbol specifications, row counts, date range, and package versions.

Optional arguments:

```bat
python scripts\\mt5_export_raw_history.py --bars 500000
python scripts\\mt5_export_raw_history.py --start-utc 2021-07-02T10:10:00Z
python scripts\\mt5_export_raw_history.py --output-dir D:\\QuantStreet\\market-data\\xauusd
```

The start boundary must include a timezone. Prefer ISO-8601 UTC with Z.

The bar request is a maximum, not a guarantee. MT5 may return fewer bars because of terminal history availability or broker-side history. The exporter reports both the number returned and number retained after the boundary.

### Historical-resolution limitation

During the initial investigation, MT5 returned daily/hourly records for older dates even when Python requested TIMEFRAME_M5. A 500,000-bar request returned 383,798 records before the configured boundary, including 3,313 earlier records. A separate read-only probe found zero exact M5 intervals among those earlier records.

The operational beginning of the approved v1 M5 dataset is **2021-07-02 10:10:00 UTC**. Earlier coarse-resolution records are not part of v1. This boundary does not certify every later row or establish that no earlier XAUUSD M5 history exists elsewhere.

Never infer a record's actual resolution solely from the requested MT5 timeframe. Check timestamp intervals and inspect the validation report. Do not silently fill gaps, interpolate, resample, or delete irregular rows.

## 5. Audit the CSV

Run:

```bat
python scripts\\mt5_validate_export.py output\\XAUUSD_M5_Exness_raw.csv
```

If the output directory is elsewhere, pass the actual CSV path.

The validator is non-mutating. It checks:
- Missing/invalid timestamps and chronological ordering.
- Duplicate timestamps.
- Missing/non-numeric/non-finite OHLC values.
- OHLC high/low consistency.
- Five-minute versus non-five-minute adjacent intervals.
- Zero tick-volume rows (reported for inspection, not deleted).
- The first sustained sequence of 100 consecutive M5 intervals and its relationship to the configured boundary.

It writes a JSON report beside the CSV by default, with a .validation.json suffix.

Status meanings:
- PASS: no detected errors or warnings.
- REVIEW_REQUIRED: no structural errors detected, but warnings (such as non-five-minute intervals) need human classification.
- FAIL: structural errors detected.

The original v1 export's validator status was `REVIEW_REQUIRED` because it contained 1,407 non-five-minute intervals. This validator status remains a description of the structural audit; it is not the same as the later research-governance decision. Roshan subsequently approved the exact fingerprinted source for controlled historical research and backtester development under the [Research Dataset v1 manifest](../RESEARCH_DATASET_V1.md).

A successful validator run is a data-integrity checkpoint, not evidence of a trading edge. A `REVIEW_REQUIRED` status must not be bypassed by hiding irregular intervals; use the experiment-level controls in the manifest.

## 6. Local data and Git policy

The nested .gitignore excludes:
- CSV exports.
- Metadata and validation JSON sidecars.
- Logs.
- Python virtual environments and caches.
- Local environment files.

**Commit scripts, dependency declarations, and documentation only.** Do not commit raw or processed market data, metadata sidecars, account identifiers, credentials, or terminal configuration.

Keep an independent backup of local datasets. GitHub is the source of truth for code and documentation, not the market-data store.

## 7. Approved v1 research boundary

The exact source identified in [Research Dataset v1](../RESEARCH_DATASET_V1.md) is approved for controlled historical research and backtester development only.

- Preserve the source CSV unchanged.
- Expose irregular timestamp intervals; never fabricate missing M5 bars.
- Keep unresolved historical schedule classifications `UNVERIFIED`.
- Require every experiment to record the source fingerprint and explicit gap/anomaly handling.
- The suspected 2021-08-08 22:00 UTC candle must remain unchanged and be explicitly handled by experiments that may use it.

This pipeline does not authorise demo forward-testing, live order placement, or production deployment with real capital. Those require separate readiness reviews and explicit approval.
