"""Public-safe constants for the high-risk crypto bot shell."""
from pathlib import Path

from common.config import HIGH_RISK_REPORT_PDF

PACKAGE_ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = PACKAGE_ROOT / "logs"
EXCEL_LOG_PATH = LOG_DIR / "high_risk_signals.xlsx"
CANDLE_LIMIT = 500
OUTPUT_PDF = HIGH_RISK_REPORT_PDF
RISK_PER_TRADE = 1_000.0
