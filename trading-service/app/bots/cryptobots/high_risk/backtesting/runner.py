"""Public placeholder for proprietary high-risk crypto backtests."""
from __future__ import annotations

from typing import Dict

import pandas as pd


def download_data(start_date: str, end_date: str, interval: str) -> Dict[str, pd.DataFrame]:
    return {}


def run_backtest(
    start_date: str,
    end_date: str,
    interval: str,
    output_pdf: str | None = None,
    *,
    write_pdf: bool = True,
) -> dict:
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
