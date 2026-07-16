"""Public placeholder for proprietary medium-risk crypto backtests."""
from __future__ import annotations

from pathlib import Path
from typing import Iterable

from medium_risk.config import INITIAL_BALANCE
from medium_risk.strategy.strategy import TradeResult


def backtest_all(write_excel: bool = True) -> tuple[float, list[TradeResult]]:
    return INITIAL_BALANCE, []


def summarize_trades(initial_balance: float, trades: list[TradeResult]) -> dict:
    return {
        "initial_balance": initial_balance,
        "final_balance": initial_balance,
        "net_profit": 0.0,
        "profit_pct": 0.0,
        "total_trades": len(trades),
    }


def generate_pdf_report(
    initial_balance: float,
    final_balance: float,
    trades: Iterable[TradeResult],
    path: str | Path,
) -> None:
    return None
