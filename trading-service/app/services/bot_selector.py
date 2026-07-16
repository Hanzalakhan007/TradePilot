"""Maps NLP parse result to public-safe bot configuration."""
from app.utils.logger import get_logger

logger = get_logger()

FOREX_RISK_MAP: dict[str, str] = {
    "low": "low_risk",
    "conservative": "low_risk",
    "medium": "medium_risk",
    "moderate": "medium_risk",
    "high": "high_risk",
    "aggressive": "high_risk",
}

CRYPTO_RISK_MAP: dict[str, str] = {
    "low": "crypto_low",
    "conservative": "crypto_low",
    "medium": "crypto_medium",
    "moderate": "crypto_medium",
    "high": "crypto_high",
    "aggressive": "crypto_high",
}

DEFAULT_PARAMS: dict[str, dict] = {
    "low_risk": {"account_balance": 10000.0, "risk_per_trade_pct": 1.0},
    "medium_risk": {"account_balance": 100_000.0, "risk_per_trade_pct": 1.0},
    "high_risk": {"account_balance": 10000.0, "risk_per_trade_pct": 1.0},
    "crypto_low": {"risk_per_trade_usd": 1000.0},
    "crypto_medium": {"risk_per_trade_usd": 1000.0},
    "crypto_high": {"risk_per_trade_usd": 1000.0},
}

DEFAULT_TIMEFRAME: dict[str, str] = {
    "forex": "1h",
    "crypto": "4h",
}

FOREX_DEFAULT_TIMEFRAME_BY_STRATEGY: dict[str, str] = {
    "medium_risk": "5m",
}

CRYPTO_DEFAULT_TIMEFRAME: dict[str, str] = {
    "crypto_low": "1d",
    "crypto_medium": "4h",
    "crypto_high": "1h",
}

_FOREX_SYMBOL_DEFAULTS: dict[str, str] = {
    "low_risk": "USDCHF",
    "medium_risk": "EURUSD",
    "high_risk": "USDCHF",
}


def _normalize_forex_symbol(bot_type: str, symbol: str) -> str:
    s = symbol.upper()
    allowed = {
        "low_risk": {"USDCHF"},
        "medium_risk": {"EURUSD"},
        "high_risk": {"USDCHF", "UK100"},
    }.get(bot_type)
    if not allowed or s in allowed:
        return s
    fallback = _FOREX_SYMBOL_DEFAULTS.get(bot_type, s)
    logger.info("forex symbol not supported by selected public bot shell; using default", requested=s)
    return fallback


def default_timeframe_for_bot(bot_type: str, market: str) -> str:
    if market == "crypto":
        return CRYPTO_DEFAULT_TIMEFRAME.get(bot_type, DEFAULT_TIMEFRAME["crypto"])
    return FOREX_DEFAULT_TIMEFRAME_BY_STRATEGY.get(
        bot_type,
        DEFAULT_TIMEFRAME.get(market, "1h"),
    )


def normalize_timeframe_for_bot(bot_type: str, market: str, timeframe: str | None) -> str:
    if market != "crypto" and bot_type in FOREX_DEFAULT_TIMEFRAME_BY_STRATEGY:
        return FOREX_DEFAULT_TIMEFRAME_BY_STRATEGY[bot_type]
    return timeframe or default_timeframe_for_bot(bot_type, market)


def select_bot(parse_result: dict) -> dict:
    risk_raw = (parse_result.get("risk_level") or "low").lower()

    markets = parse_result.get("market") or []
    if isinstance(markets, list):
        market = (markets[0] if markets else "forex").lower()
    else:
        market = str(markets or "forex").lower()

    bot_type = CRYPTO_RISK_MAP.get(risk_raw, "crypto_low") if market == "crypto" else FOREX_RISK_MAP.get(risk_raw, "low_risk")
    default_symbol = "BTCUSDT" if market == "crypto" else _FOREX_SYMBOL_DEFAULTS.get(bot_type, "EURUSD")
    symbol = (parse_result.get("symbol") or default_symbol).upper()
    if market != "crypto":
        symbol = _normalize_forex_symbol(bot_type, symbol)

    timeframe = normalize_timeframe_for_bot(bot_type, market, parse_result.get("timeframe"))
    params = dict(DEFAULT_PARAMS[bot_type])

    sl_pips = parse_result.get("stop_loss_pips")
    tp_pips = parse_result.get("take_profit_pips")
    if sl_pips and tp_pips and sl_pips > 0:
        params["reward_ratio"] = round(tp_pips / sl_pips, 2)

    logger.info(
        "bot selected from parse",
        risk_level=risk_raw,
        bot_type=bot_type,
        symbol=symbol,
        market=market,
        timeframe=timeframe,
    )

    return {
        "bot_type": bot_type,
        "symbol": symbol,
        "market": market,
        "timeframe": timeframe,
        "parameters": params,
    }
