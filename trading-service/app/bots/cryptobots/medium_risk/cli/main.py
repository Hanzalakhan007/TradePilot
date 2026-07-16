"""Public placeholder CLI for the medium-risk crypto bot."""
from __future__ import annotations

import argparse

from medium_risk.backtesting.backtest import backtest_all


def detect_latest_entry(*args, **kwargs):
    return None


def run_live(*args, **kwargs) -> dict:
    return {"public_placeholder": True, "signal": None}


def parse_args():
    parser = argparse.ArgumentParser(description="Medium-risk crypto bot public shell")
    parser.add_argument("cmd", choices=["backtest", "live"])
    return parser.parse_args()


def main():
    args = parse_args()
    if args.cmd == "backtest":
        backtest_all()
    else:
        run_live()


if __name__ == "__main__":
    main()
