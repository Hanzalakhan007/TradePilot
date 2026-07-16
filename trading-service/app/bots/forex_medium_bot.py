"""Public-safe forex medium-risk bot shell.

Production strategy logic is proprietary and intentionally omitted from the
public repository. The class remains for architecture and API review.
"""
from __future__ import annotations

from app.bots.base_bot import BaseBot


class ForexMediumBot(BaseBot):
    ALLOWED_SYMBOLS = {"EURUSD"}

    def __init__(self, symbol: str, timeframe: str, parameters: dict):
        if symbol.upper() not in self.ALLOWED_SYMBOLS:
            raise ValueError(f"ForexMediumBot only trades {self.ALLOWED_SYMBOLS}, got '{symbol}'")
        defaults = {
            "account_balance": 100_000.0,
            "risk_per_trade_pct": 1.0,
            "reward_ratio": 1.5,
        }
        defaults.update(parameters)
        super().__init__(symbol.upper(), timeframe, defaults)
        self._last_signal = None
        self._candle_buffer: list[dict] = []

    def update_balance(self, balance: float) -> None:
        self.parameters["account_balance"] = float(balance)

    def step(self, candle: dict) -> str:
        self._candle_buffer.append(candle)
        return "hold"

    def analyze(self, candles: list[dict]) -> str:
        self._candle_buffer = list(candles)
        return "hold"

    def calculate_stop_loss(self, entry_price: float, side: str) -> float:
        pct = 0.01
        return round(entry_price * (1 - pct), 5) if side == "buy" else round(entry_price * (1 + pct), 5)

    def calculate_take_profit(self, entry_price: float, side: str) -> float:
        pct = 0.015
        return round(entry_price * (1 + pct), 5) if side == "buy" else round(entry_price * (1 - pct), 5)

    def calculate_position_size(self, balance: float, risk_pct: float = 1.0) -> float:
        pct = float(self.parameters.get("risk_per_trade_pct", risk_pct))
        return round(float(balance) * (pct / 100.0), 2)

    def get_signal_details(self) -> dict | None:
        return None

    def get_strategy_state(self) -> dict:
        return {"public_placeholder": True, "status": "proprietary strategy omitted"}

    def reset_state(self) -> None:
        self._last_signal = None
        self._candle_buffer = []

    def update_parameters(self, new_params: dict) -> None:
        super().update_parameters(new_params)
