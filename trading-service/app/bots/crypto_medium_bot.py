"""Public-safe crypto medium-risk bot shell."""
from __future__ import annotations

from app.bots.base_bot import BaseBot


class CryptoMediumBot(BaseBot):
    def __init__(self, symbol: str, timeframe: str, parameters: dict):
        defaults = {"risk_per_trade_usd": 1000.0}
        defaults.update(parameters)
        super().__init__(symbol.upper(), timeframe, defaults)

    def analyze(self, candles: list[dict]) -> str:
        return "hold"

    def calculate_stop_loss(self, entry_price: float, side: str) -> float:
        return entry_price * 0.99 if side == "buy" else entry_price * 1.01

    def calculate_take_profit(self, entry_price: float, side: str) -> float:
        return entry_price * 1.02 if side == "buy" else entry_price * 0.98
