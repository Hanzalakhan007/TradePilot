"""Public placeholder for proprietary low-risk crypto backtests."""
from __future__ import annotations

from typing import Any, Dict

import pandas as pd


def download_data(pair: str, start: str, end: str) -> pd.DataFrame:
    return pd.DataFrame()


def run_full_backtest(output_pdf: str | None = None, *, write_pdf: bool = True) -> Dict[str, Any]:
    return {
        "total_trades": 0,
        "winning_trades": 0,
        "win_rate": 0.0,
        "gross_profit_usd": 0.0,
        "gross_loss_usd": 0.0,
        "total_pnl_usd": 0.0,
        "total_profit_pct": 0.0,
        "trades": [],
    }
