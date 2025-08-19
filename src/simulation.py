from datetime import datetime, timedelta
import json
from agents.portfolio_manager import PortfolioManager
from tools.api import (
    get_prices,
    get_financial_metrics,
    get_company_news,
)


def preload_cache(tickers):
    end_date = "2024-02-01"
    start_date = "2023-07-01"

    for ticker in tickers:
        print(f"Preloading cache for {ticker}...")

        get_prices(ticker, start_date, end_date)
        get_financial_metrics(ticker, end_date)
        get_company_news(ticker, end_date, start_date)

    print("✅ Cache preloaded.")


tickers = ["AAPL", "MSFT", "TSLA", "NVDA"]
preload_cache(tickers)

start_date = datetime(2024, 1, 1)
weeks = 4
portfolio_path = "src/data/portfolio.json"

# Load initial portfolio and prices for value calculation
with open(portfolio_path, "r") as f:
    initial_portfolio = json.load(f)

initial_prices = {}
for ticker in tickers:
    one_month_before = (start_date - timedelta(days=30)).strftime("%Y-%m-%d")
    prices_list = get_prices(ticker, one_month_before, start_date.strftime("%Y-%m-%d"))
    if prices_list:
        initial_prices[ticker] = prices_list[-1].close
    else:
        print(
            f"Warning: No price data for {ticker} before {start_date.strftime('%Y-%m-%d')}"
        )
        initial_prices[ticker] = 0.0

initial_value = initial_portfolio["cash"] + sum(
    initial_prices[t] * initial_portfolio["positions"][t]["long"] for t in tickers
)
print(f"Initial portfolio value: ${initial_value:.2f}")

for week in range(weeks):
    # Set simulation date range for this week
    sim_start_dt = start_date + timedelta(weeks=week)
    sim_end_dt = start_date + timedelta(weeks=week + 1)
    sim_start = sim_start_dt.strftime("%Y-%m-%d")
    sim_end = sim_end_dt.strftime("%Y-%m-%d")

    # Run portfolio manager
    agent = PortfolioManager(start_date=sim_start, end_date=sim_end, tickers=tickers)
    result = agent.analyze()

    # Get latest prices for tickers at sim_end
    prices = {}
    for ticker in tickers:
        one_month_before = (sim_end_dt - timedelta(days=30)).strftime("%Y-%m-%d")
        prices_list = get_prices(ticker, one_month_before, sim_end)
        if prices_list:
            prices[ticker] = prices_list[-1].close
        else:
            print(f"Warning: No price data for {ticker} before {sim_end}")
            prices[ticker] = 0.0

    # Load current portfolio
    with open(portfolio_path, "r") as f:
        portfolio = json.load(f)

    # Apply decisions to portfolio
    for ticker, decision in result.decisions.items():
        action = decision.action
        qty = decision.quantity
        price = prices[ticker]
        # Update portfolio['positions'] and portfolio['cash'] based on action
        # Example for buy:
        if action == "buy":
            portfolio["positions"][ticker]["long"] += qty
            portfolio["cash"] -= qty * price
            portfolio["positions"][ticker]["long_cost_basis"] = price
        elif action == "sell":
            portfolio["positions"][ticker]["long"] -= qty
            portfolio["cash"] += qty * price
        elif action == "short":
            portfolio["positions"][ticker]["short"] += qty
            portfolio["cash"] += qty * price  # Receive cash from short sale
            portfolio["positions"][ticker]["short_cost_basis"] = price
        elif action == "cover":
            portfolio["positions"][ticker]["short"] -= qty
            portfolio["cash"] -= qty * price  # Pay cash to buy back shares
        elif action == "hold":
            pass  # No change

    # Save updated portfolio
    with open(portfolio_path, "w") as f:
        json.dump(portfolio, f, indent=2)

    print(
        f"Week {week+1} portfolio value: ${(portfolio['cash'] + sum(prices[t] * portfolio['positions'][t]['long'] for t in tickers)):.2f}"
    )

# After simulation, print final value and increase
with open(portfolio_path, "r") as f:
    final_portfolio = json.load(f)  # read updated portfolio.json

final_prices = {}
for ticker in tickers:
    one_month_before = (sim_end_dt - timedelta(days=30)).strftime("%Y-%m-%d")
    prices_list = get_prices(ticker, one_month_before, sim_end)
    if prices_list:
        final_prices[ticker] = prices_list[-1].close
    else:
        print(f"Warning: No price data for {ticker} before {sim_end}")
        final_prices[ticker] = 0.0

final_value = final_portfolio["cash"] + sum(
    final_prices[t] * final_portfolio["positions"][t]["long"] for t in tickers
)

print(f"Final portfolio value after {weeks} weeks: ${final_value:.2f}")
print(f"Increase in value: ${final_value - initial_value:.2f}")
