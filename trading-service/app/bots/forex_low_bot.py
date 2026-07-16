"""Public-safe forex low-risk bot shell.

Production strategy logic is proprietary and intentionally omitted from the
public repository. The class remains so the API, registry, and UI flows can be
reviewed without exposing signal-generation rules.
"""
from __future__ import annotations

from app.bots.base_bot import BaseBot


class ForexLowBot(BaseBot):
    ALLOWED_SYMBOLS = {"USDCHF"}

    def __init__(self, symbol: str, timeframe: str, parameters: dict):
        if symbol.upper() not in self.ALLOWED_SYMBOLS:
            raise ValueError(f"ForexLowBot only trades {self.ALLOWED_SYMBOLS}, got '{symbol}'")
        defaults = {
            "account_balance": 10000.0,
            "risk_per_trade_pct": 1.0,
            "reward_ratio": 2.0,
        }
        defaults.update(parameters)
        super().__init__(symbol.upper(), timeframe, defaults)
        self._last_signal = None

    def update_balance(self, balance: float) -> None:
        self.parameters["account_balance"] = float(balance)

    def step(self, candle: dict) -> str:
        return "hold"

    def analyze(self, candles: list[dict]) -> str:
        return "hold"

    def calculate_stop_loss(self, entry_price: float, side: str) -> float:
        pct = 0.01
        return round(entry_price * (1 - pct), 5) if side == "buy" else round(entry_price * (1 + pct), 5)

    def calculate_take_profit(self, entry_price: float, side: str) -> float:
        pct = 0.02
        return round(entry_price * (1 + pct), 5) if side == "buy" else round(entry_price * (1 - pct), 5)

    def calculate_position_size(self, balance: float, risk_pct: float | None = None) -> float:
        actual_risk_pct = risk_pct if risk_pct is not None else self.parameters["risk_per_trade_pct"]
        return round(float(balance) * (float(actual_risk_pct) / 100), 2)

    def get_signal_details(self) -> dict | None:
        return None

    def get_engine_state(self) -> dict:
        return {"public_placeholder": True, "status": "proprietary strategy omitted"}

    def reset_state(self) -> None:
        self._last_signal = None
