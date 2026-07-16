"""Public-safe scripted backtest runner.

Production strategy and backtesting logic is proprietary and intentionally
omitted from this public repository.
"""
from __future__ import annotations

from app.schemas.backtest import BacktestResult
from app.utils.logger import get_logger

logger = get_logger()

FOREX_SCRIPT_TYPES = frozenset({"low_risk", "medium_risk", "high_risk"})
CRYPTO_SCRIPT_TYPES = frozenset({"crypto_low", "crypto_medium", "crypto_high"})
SCRIPT_ALLOWED = FOREX_SCRIPT_TYPES | CRYPTO_SCRIPT_TYPES


async def run_script_style_backtest(
    bot_type: str,
    symbol: str,
    timeframe: str,
    *,
    days: int = 30,
    parameters: dict | None = None,
) -> BacktestResult:
    if bot_type not in SCRIPT_ALLOWED:
        raise ValueError(f"Unknown script-style backtest type: {bot_type}")
    logger.info("public placeholder scripted backtest requested", bot_type=bot_type, symbol=symbol)
    return BacktestResult()
