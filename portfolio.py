#!/usr/bin/env python3
"""Portfolio tracker.

python3 portfolio.py          prices from sample_prices.csv
python3 portfolio.py --live   live prices (pip install yfinance)
"""
import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).parent
PRICES_FILE = HERE / "sample_prices.csv"
SUMMARY_FILE = HERE / "portfolio_summary.csv"
FIELDS = ["ticker", "shares", "avg_buy_price", "current_price",
          "invested_capital", "market_value", "gain_loss", "gain_loss_pct"]


def positive(text):
    value = float(text)
    if not math.isfinite(value) or value <= 0:
        raise ValueError
    return value


def ask(prompt):
    while True:
        try:
            return positive(input(prompt).strip())
        except ValueError:
            print("  Enter a number greater than 0.")


def load_positions():
    """Return {ticker: {"shares": x, "invested": y}} from the last summary."""
    if not SUMMARY_FILE.exists():
        return {}
    with SUMMARY_FILE.open(newline="") as f:
        return {r["ticker"]: {"shares": positive(r["shares"]),
                              "invested": positive(r["invested_capital"])}
                for r in csv.DictReader(f) if r["ticker"] != "TOTAL"}


def lookup_price(ticker, live, samples):
    if live:
        try:
            import yfinance as yf
            return positive(yf.Ticker(ticker).fast_info["last_price"])
        except Exception:
            print(f"  No live price for {ticker}.")
    elif ticker in samples:
        return samples[ticker]
    return ask(f"  Current price for {ticker}: ")


def write_summary(positions, prices):
    rows, total_cost, total_value = [], 0.0, 0.0
    for ticker, p in sorted(positions.items()):
        value = p["shares"] * prices[ticker]
        gain = value - p["invested"]
        total_cost += p["invested"]
        total_value += value
        rows.append({
            "ticker": ticker, "shares": p["shares"],
            "avg_buy_price": round(p["invested"] / p["shares"], 4),
            "current_price": round(prices[ticker], 4),
            "invested_capital": round(p["invested"], 6),
            "market_value": round(value, 2), "gain_loss": round(gain, 2),
            "gain_loss_pct": round(gain / p["invested"] * 100, 2)})
    if rows:
        gain = total_value - total_cost
        rows.append({
            "ticker": "TOTAL", "invested_capital": round(total_cost, 2),
            "market_value": round(total_value, 2), "gain_loss": round(gain, 2),
            "gain_loss_pct": round(gain / total_cost * 100, 2)})
    with SUMMARY_FILE.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    return rows


def main():
    live = "--live" in sys.argv
    samples = {}
    if PRICES_FILE.exists():
        with PRICES_FILE.open(newline="") as f:
            samples = {r["ticker"].upper(): positive(r["price"])
                       for r in csv.DictReader(f)}
    positions = load_positions()

    while True:
        ticker = input("Ticker (blank to finish): ").strip().upper()
        if not ticker:
            break
        if not ticker.replace(".", "").replace("-", "").isalnum() or ticker == "TOTAL":
            print("  Invalid ticker.")
            continue
        shares = ask("Shares: ")
        buy = ask("Buy price: ")
        p = positions.setdefault(ticker, {"shares": 0.0, "invested": 0.0})
        p["shares"] += shares
        p["invested"] += shares * buy

    if not positions:
        print("No positions entered.")
        return
    prices = {t: lookup_price(t, live, samples) for t in positions}
    for r in write_summary(positions, prices):
        print(f"{r['ticker']:<8} value {r['market_value']:>12,.2f}   "
              f"{r['gain_loss_pct']:+.2f}%")
    total_cost = sum(p["invested"] for p in positions.values())
    print(f"Invested: {total_cost:,.2f}. Saved to {SUMMARY_FILE.name}")


if __name__ == "__main__":
    main()
