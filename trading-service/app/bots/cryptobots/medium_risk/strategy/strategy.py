"""Public placeholder for proprietary medium-risk crypto strategy logic."""
from __future__ import annotations

from dataclasses import dataclass
from typing import List

import pandas as pd


@dataclass
class TradeResult:
    symbol: str
    entry_time: pd.Timestamp
    exit_time: pd.Timestamp
    entry_price: float
    exit_price: float
    stop_price: float
    target_price: float | None
    position_size: float
    pnl: float
    wallet_before: float
    wallet_after: float
    reason: str


def run_backtest_for_symbol(
    symbol: str,
    df: pd.DataFrame,
    initial_balance: float,
    *args,
    **kwargs,
) -> tuple[float, List[TradeResult]]:
    return initial_balance, []
