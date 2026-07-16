"""Public placeholder for proprietary forex medium-risk strategy logic.

The production implementation is intentionally excluded from this public
repository. This module keeps the import surface intact for reviewers.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Tuple

import pandas as pd


@dataclass
class ForexMediumSignal:
    action: str
    entry_price: float
    quantity: float
    stop_loss: float
    take_profit: float
    reference_level: float


class ForexMediumStrategy:
    def __init__(
        self,
        account_balance: float = 100_000.0,
        risk_per_trade_pct: float = 1.0,
        **kwargs,
    ):
        self.account_balance = account_balance
        self.risk_per_trade_pct = risk_per_trade_pct
        self.reset_state()

    def reset_state(self) -> None:
        self.reference_level: Optional[float] = None
        self.sequence_active = False
        self.entry_ready = False

    def calculate_position_size(
        self, entry_price: float
    ) -> Tuple[Optional[float], Optional[float], Optional[float]]:
        risk_pct = max(float(self.risk_per_trade_pct), 0.0) / 100.0
        risk_usd = max(float(self.account_balance) * risk_pct, 0.0)
        stop_loss = entry_price * 0.99
        take_profit = entry_price * 1.02
        quantity = risk_usd / max(entry_price - stop_loss, 1e-9)
        return float(quantity), float(stop_loss), float(take_profit)

    def process_candle(self, df: pd.DataFrame, current_index: int) -> Optional[ForexMediumSignal]:
        return None


BOSSignal = ForexMediumSignal
BOSRetestStrategy = ForexMediumStrategy
