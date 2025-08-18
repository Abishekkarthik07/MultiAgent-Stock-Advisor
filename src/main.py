from datetime import datetime, timedelta
from pprint import pprint

from tools.api import (
    get_prices,
    get_financial_metrics,
    get_company_news,
)

from agents.portfolio_manager import PortfolioManager


def preload_cache(tickers):
    today = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - timedelta(days=50)).strftime("%Y-%m-%d")

    for ticker in tickers:
        print(f"Preloading cache for {ticker}...")

        get_prices(ticker, start_date, today)
        get_financial_metrics(ticker, today)
        get_company_news(ticker, today, start_date)

    print("✅ Cache preloaded.")


def main():
    tickers = ["AAPL", "MSFT"]
    preload_cache(tickers)

    agent = PortfolioManager(
        start_date="2024-01-01", end_date="2024-12-31", tickers=tickers
    )

    # Analyze tickers
    results = agent.analyze()

    print("Analysis Results:")
    pprint(results.model_dump(), indent=2)


main()
