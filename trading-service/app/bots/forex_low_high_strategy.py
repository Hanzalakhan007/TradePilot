"""Public placeholder for proprietary forex low/high strategy logic.

The production implementation is intentionally excluded from this public
repository. This module preserves a small public interface so the service
architecture can be reviewed without exposing signal-generation rules.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal

Stage = Literal["Wait", "Done"]
TP_R_MULTIPLE: float = 2.0


@dataclass
class RangeDayState:
    can_trade_today: bool = False
    stage: Stage = "Wait"
    range_high: float | None = None
    range_low: float | None = None
    range_mid: float | None = None
    range_end_time: datetime | None = None
    day_key: str | None = None


@dataclass
class StrategyConfig:
    risk_per_trade_usd: float = 1000.0
    reward_ratio: float = 2.0
    max_wait_hours: float = 1.5


@dataclass
class Signal:
    side: Literal["long", "short"]
    entry: float
    stop: float
    take_profit: float
    units: int


@dataclass
class EngineState:
    bar_index: int = -1
    day: RangeDayState = field(default_factory=RangeDayState)


def process_bar(
    *,
    state: EngineState,
    candle_time: datetime,
    open_: float,
    high: float,
    low: float,
    close: float,
    mid_price_for_sizing: float,
    cfg: StrategyConfig,
    min_units: int = 1000,
) -> tuple[EngineState, Signal | None]:
    state.bar_index += 1
    return state, None


def compute_units_usd_risk(
    risk_usd: float,
    entry: float,
    stop: float,
    mid_for_conversion: float,
    min_units: int = 1000,
) -> int:
    return max(int(min_units), 0)
