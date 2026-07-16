"""Public-safe runtime adapter for crypto bot execution.

The production live signal logic is proprietary and intentionally omitted from
this public repository. The adapter keeps the same service boundary and returns
no live signal in the public build.
"""
from __future__ import annotations

from typing import Any

from app.schemas.trade import TradeSignal

CRYPTOBOT_TYPES = {"crypto_low", "crypto_medium", "crypto_high"}
CRYPTOBOT_CANDLE_COUNT = 500


def is_cryptobot_type(bot_type: str) -> bool:
    return bot_type in CRYPTOBOT_TYPES


def required_cryptobot_candle_count(bot_type: str) -> int:
    return CRYPTOBOT_CANDLE_COUNT if bot_type in CRYPTOBOT_TYPES else 100


def supported_cryptobot_symbols(bot_type: str) -> list[str]:
    if bot_type in CRYPTOBOT_TYPES:
        return ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT"]
    return []


def build_cryptobot_trade_signal(
    *,
    bot_type: str,
    symbol: str,
    parameters: dict[str, Any],
    candles: list[dict[str, Any]],
) -> TradeSignal | None:
    if bot_type not in CRYPTOBOT_TYPES:
        raise ValueError(f"Unsupported cryptobot type: {bot_type}")
    return None
