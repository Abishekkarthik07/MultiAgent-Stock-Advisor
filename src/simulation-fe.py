from datetime import datetime, timedelta
import json
from agents.portfolio_manager import PortfolioManager
from tools.api import (
    get_prices,
    get_financial_metrics,
    get_company_news,
)
import argparse
import sys


def preload_cache(tickers, input_start_date, end_date):
    end_date = end_date

    # preload cache with data of one year before start of investing date
    start_date = (
        datetime.strptime(input_start_date, "%Y-%m-%d") - timedelta(days=365)
    ).strftime("%Y-%m-%d")
    # print(start_date)
    # print(end_date)

    for ticker in tickers:
        # print(f"Preloading cache for {ticker}...")

        get_prices(ticker, start_date, end_date)
        get_financial_metrics(ticker, end_date)
        get_company_news(ticker, end_date, start_date)

    # print("✅ Cache preloaded.")


def run_portfolio_simulation(
    start_date: str,
    end_date: str,
    tickers: list[str],
    interval: int,
    portfolio_path: str = "src/data/portfolio-test.json",
):
    """
    Run a generic portfolio simulation.

    Args:
        start_date (str): Start date in YYYY-MM-DD
        end_date (str): End date in YYYY-MM-DD
        tickers (list[str]): List of tickers
        interval (int): Number of days between investment sessions
        portfolio_path (str): Path to portfolio-test.json

    Returns:
        dict: {date: {"portfolio_value": float, "portfolio": dict}}
    """

    preload_cache(tickers, start_date, end_date)

    results = {}

    start_dt = datetime.strptime(start_date, "%Y-%m-%d")
    end_dt = datetime.strptime(end_date, "%Y-%m-%d")

    # Load initial portfolio
    with open(portfolio_path, "r") as f:
        portfolio = json.load(f)

    current_dt = start_dt
    while current_dt < end_dt:
        sim_start = current_dt.strftime("%Y-%m-%d")
        sim_end = (current_dt + timedelta(days=interval)).strftime("%Y-%m-%d")

        # Run portfolio manager
        agent = PortfolioManager(
            start_date=sim_start,
            end_date=sim_end,
            tickers=tickers,
            portfolioFileName="portfolio-test.json",
        )
        result = agent.analyze()

        # Get latest prices at sim_end
        prices = {}
        for ticker in tickers:
            one_month_before = (current_dt - timedelta(days=30)).strftime("%Y-%m-%d")
            prices_list = get_prices(ticker, one_month_before, sim_end)
            if prices_list:
                prices[ticker] = prices_list[-1].close
            else:
                prices[ticker] = 0.0

        # Apply agent decisions
        for ticker, decision in result.decisions.items():
            action = decision.action
            qty = decision.quantity
            price = prices.get(ticker, 0.0)

            if action == "buy":
                portfolio["positions"][ticker]["long_qty"] += qty
                portfolio["cash"] -= qty * price
                portfolio["positions"][ticker]["long_cost_basis"] = price
            elif action == "sell":
                portfolio["positions"][ticker]["long_qty"] -= qty
                portfolio["cash"] += qty * price
            elif action == "short":
                portfolio["positions"][ticker]["short_qty"] += qty
                portfolio["cash"] += qty * price
                portfolio["positions"][ticker]["short_cost_basis"] = price
            elif action == "cover":
                portfolio["positions"][ticker]["short_qty"] -= qty
                portfolio["cash"] -= qty * price
            elif action == "hold":
                pass

        # Save updated portfolio
        with open(portfolio_path, "w") as f:
            json.dump(portfolio, f, indent=2)

        # Calculate portfolio value
        portfolio_value = portfolio["cash"] + sum(
            prices.get(t, 0.0) * portfolio["positions"][t]["long_qty"] for t in tickers
        )

        # Store snapshot
        results[sim_end] = {
            "portfolio_value": portfolio_value,
            "portfolio": portfolio.copy(),  # shallow copy so each date has snapshot
        }

        # Move to next interval
        current_dt += timedelta(days=interval)

    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--start_date", required=True)
    parser.add_argument("--end_date", required=True)
    parser.add_argument(
        "--tickers", nargs="+", required=True
    )  # space-separated tickers
    parser.add_argument("--interval", type=int, required=True)
    parser.add_argument("--portfolio_path", default="src/data/portfolio-test.json")
    args = parser.parse_args()

    results = {
        "2024-01-08": {
            "portfolio_value": 1203081.0,
            "portfolio": {
                "cash": 1203081.0,
                "margin_requirement": 0.5,
                "margin_used": 0.0,
                "positions": {
                    "AAPL": {
                        "long": 0,
                        "short": 500,
                        "long_cost_basis": 0.0,
                        "short_cost_basis": 187.68,
                    },
                    "MSFT": {
                        "long": 0,
                        "short": 0,
                        "long_cost_basis": 374.69,
                        "short_cost_basis": 374.69,
                    },
                    "NVDA": {
                        "long": 750,
                        "short": 0,
                        "long_cost_basis": 54.71,
                        "short_cost_basis": 0.0,
                    },
                    "TSLA": {
                        "long": 0,
                        "short": 400,
                        "long_cost_basis": 0.0,
                        "short_cost_basis": 190.93,
                    },
                },
            },
        },
        "2024-01-15": {
            "portfolio_value": 1050187.5,
            "portfolio": {
                "cash": 1050187.5,
                "margin_requirement": 0.5,
                "margin_used": 0.0,
                "positions": {
                    "AAPL": {
                        "long": 0,
                        "short": 500,
                        "long_cost_basis": 0.0,
                        "short_cost_basis": 187.68,
                    },
                    "MSFT": {
                        "long": 0,
                        "short": 0,
                        "long_cost_basis": 374.69,
                        "short_cost_basis": 374.69,
                    },
                    "NVDA": {
                        "long": 750,
                        "short": 0,
                        "long_cost_basis": 54.71,
                        "short_cost_basis": 0.0,
                    },
                    "TSLA": {
                        "long": 0,
                        "short": 400,
                        "long_cost_basis": 0.0,
                        "short_cost_basis": 190.93,
                    },
                },
            },
        },
        "2024-01-22": {
            "portfolio_value": 1147132.5,
            "portfolio": {
                "cash": 1147132.5,
                "margin_requirement": 0.5,
                "margin_used": 0.0,
                "positions": {
                    "AAPL": {
                        "long": 0,
                        "short": 500,
                        "long_cost_basis": 0.0,
                        "short_cost_basis": 187.68,
                    },
                    "MSFT": {
                        "long": 0,
                        "short": 0,
                        "long_cost_basis": 374.69,
                        "short_cost_basis": 374.69,
                    },
                    "NVDA": {
                        "long": 750,
                        "short": 0,
                        "long_cost_basis": 54.71,
                        "short_cost_basis": 0.0,
                    },
                    "TSLA": {
                        "long": 0,
                        "short": 400,
                        "long_cost_basis": 0.0,
                        "short_cost_basis": 190.93,
                    },
                },
            },
        },
        "2024-01-29": {
            "portfolio_value": 1051267.5,
            "portfolio": {
                "cash": 1051267.5,
                "margin_requirement": 0.5,
                "margin_used": 0.0,
                "positions": {
                    "AAPL": {
                        "long": 0,
                        "short": 500,
                        "long_cost_basis": 0.0,
                        "short_cost_basis": 187.68,
                    },
                    "MSFT": {
                        "long": 0,
                        "short": 0,
                        "long_cost_basis": 374.69,
                        "short_cost_basis": 374.69,
                    },
                    "NVDA": {
                        "long": 750,
                        "short": 0,
                        "long_cost_basis": 54.71,
                        "short_cost_basis": 0.0,
                    },
                    "TSLA": {
                        "long": 0,
                        "short": 400,
                        "long_cost_basis": 0.0,
                        "short_cost_basis": 190.93,
                    },
                },
            },
        },
        "2024-02-05": {
            "portfolio_value": 1145107.5,
            "portfolio": {
                "cash": 1145107.5,
                "margin_requirement": 0.5,
                "margin_used": 0.0,
                "positions": {
                    "AAPL": {
                        "long": 0,
                        "short": 500,
                        "long_cost_basis": 0.0,
                        "short_cost_basis": 187.68,
                    },
                    "MSFT": {
                        "long": 0,
                        "short": 0,
                        "long_cost_basis": 374.69,
                        "short_cost_basis": 374.69,
                    },
                    "NVDA": {
                        "long": 750,
                        "short": 0,
                        "long_cost_basis": 54.71,
                        "short_cost_basis": 0.0,
                    },
                    "TSLA": {
                        "long": 0,
                        "short": 400,
                        "long_cost_basis": 0.0,
                        "short_cost_basis": 190.93,
                    },
                },
            },
        },
    }

    """results = run_portfolio_simulation(
        start_date=args.start_date,
        end_date=args.end_date,
        tickers=args.tickers,
        interval=args.interval,
        portfolio_path=args.portfolio_path,
    )"""

    # Dump results as JSON so C# can read it
    json.dump(results, sys.stdout)
    sys.stdout.flush()
