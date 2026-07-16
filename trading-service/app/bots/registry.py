from app.bots.base_bot import BaseBot
from app.bots.crypto_high_bot import CryptoHighBot
from app.bots.crypto_low_bot import CryptoLowBot
from app.bots.crypto_medium_bot import CryptoMediumBot
from app.bots.forex_high_bot import ForexHighBot
from app.bots.forex_low_bot import ForexLowBot
from app.bots.forex_medium_bot import ForexMediumBot

BOT_REGISTRY: dict[str, type[BaseBot]] = {
    "low_risk": ForexLowBot,
    "medium_risk": ForexMediumBot,
    "high_risk": ForexHighBot,
    "crypto_low": CryptoLowBot,
    "crypto_medium": CryptoMediumBot,
    "crypto_high": CryptoHighBot,
}


def create_bot(bot_type: str, symbol: str, timeframe: str, parameters: dict) -> BaseBot:
    bot_class = BOT_REGISTRY.get(bot_type)
    if not bot_class:
        raise ValueError(f"Unknown bot type: {bot_type}. Available: {list(BOT_REGISTRY.keys())}")
    return bot_class(symbol=symbol, timeframe=timeframe, parameters=parameters)


def list_bot_types() -> list[str]:
    return list(BOT_REGISTRY.keys())
