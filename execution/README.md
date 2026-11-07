# Execution

Execution is a future system boundary. MT5 is the initial intended platform, with broker and exchange integrations considered later.

Keep live order handling separate from research/backtest logic. Any implementation will require explicit safeguards, failure handling, and testing; this directory is not a live-trading authorization.
