"""Public-safe constants for the medium-risk crypto bot shell."""
from pathlib import Path

from common.config import MEDIUM_RISK_REPORT_PDF

PACKAGE_ROOT = Path(__file__).resolve().parent.parent
STRATEGY_DIR = PACKAGE_ROOT / "strategy"
LOG_DIR = PACKAGE_ROOT / "logs"
BACKTEST_STATS_PDF = MEDIUM_RISK_REPORT_PDF

SYMBOLS = ["BTC/USDT", "ETH/USDT", "SOL/USDT", "BNB/USDT"]
TIMEFRAME = "4h"
CANDLE_LIMIT = 500
BACKTEST_CANDLE_LIMIT = 1500

INITIAL_BALANCE = 100_000.0
FIXED_RISK = 1_000.0
PUBLIC_PLACEHOLDER = True
DRY_RUN_DEFAULT = True

PINESCRIPT_FILE = STRATEGY_DIR / "strategy_pinescript.txt"
EXCEL_LOG_PATH = LOG_DIR / "trade_log.xlsx"
