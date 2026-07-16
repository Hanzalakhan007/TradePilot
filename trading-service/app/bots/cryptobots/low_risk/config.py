"""Public-safe constants for the low-risk crypto bot shell."""
from pathlib import Path

from common.config import LOW_RISK_REPORT_PDF

PACKAGE_ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = PACKAGE_ROOT / "logs"

PAIRS = ["BTC-USD", "ETH-USD", "BNB-USD", "SOL-USD"]
INITIAL_WALLET = 100_000.0
RISK_PER_TRADE = 1_000.0
START_DATE = "2025-01-01"
END_DATE = "2025-12-31"
OUTPUT_PDF = LOW_RISK_REPORT_PDF
TIMEFRAME = "1d"

PUBLIC_PLACEHOLDER = True

EXCEL_LOG_PATH = LOG_DIR / "low_risk_signals.xlsx"
CANDLE_LIMIT = 500
