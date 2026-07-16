"""Public-safe backtesting facade.

The production backtesting implementation is proprietary and intentionally
omitted from this public repository. The endpoint contract remains available so
reviewers can understand the service boundary.
"""
from __future__ import annotations

from app.schemas.backtest import BacktestRequest, BacktestResult
from app.utils.logger import get_logger

logger = get_logger()


async def run_backtest(request: BacktestRequest) -> BacktestResult:
    logger.info(
        "public placeholder backtest requested",
        bot_type=request.bot_type,
        symbol=request.symbol,
        timeframe=request.timeframe,
    )
    return BacktestResult()
