"""Public placeholder CLI for the low-risk crypto bot."""
from __future__ import annotations

import argparse

from low_risk.backtesting.runner import run_full_backtest


def run_live(*args, **kwargs) -> dict:
    return {"public_placeholder": True, "signal": None}


def parse_args():
    parser = argparse.ArgumentParser(description="Low-risk crypto bot public shell")
    parser.add_argument("cmd", choices=["backtest", "live"])
    return parser.parse_args()


def main():
    args = parse_args()
    if args.cmd == "backtest":
        run_full_backtest()
    else:
        run_live()


if __name__ == "__main__":
    main()
