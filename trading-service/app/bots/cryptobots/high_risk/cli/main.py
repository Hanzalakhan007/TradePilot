"""Public placeholder CLI for the high-risk crypto bot."""
from __future__ import annotations

import argparse

from high_risk.backtesting.runner import run_backtest


def run_live(*args, **kwargs) -> dict:
    return {"public_placeholder": True, "signal": None}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="High-risk crypto bot public shell")
    parser.add_argument("cmd", choices=["backtest", "live"])
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.cmd == "backtest":
        run_backtest(start_date="", end_date="", interval="")
    else:
        run_live()


if __name__ == "__main__":
    main()
