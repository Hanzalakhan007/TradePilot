"""Public-safe adapter for proprietary crypto backtests."""
from __future__ import annotations

from app.schemas.backtest import BacktestResult
from app.utils.logger import get_logger

logger = get_logger()


async def run_cryptobots_script_backtest(bot_type: str, *, days: int) -> BacktestResult:
    logger.info("public placeholder crypto backtest requested", bot_type=bot_type, days=days)
    return BacktestResult()
