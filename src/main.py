"""from tools.api import get_prices
from tools.llm import test_llm
import os

# testing api response
prices = get_prices(
    ticker="AAPL",
    start_date="2025-08-01",
    end_date="2025-08-14",
    api_key=os.environ.get("FINANCIAL_DATA_API_KEY"),
)
"""

# print("Prices:", prices)


# testing deepseek api
"""
prompt = "What is the capital of Egypt?"
response = test_llm(prompt)
print("LLM Response:", response)
"""
from datetime import datetime, timedelta
from tools.api import (
    get_prices,
    get_financial_metrics,
    get_company_news,
    get_cache,  # optional, only if you want direct access
)
from agents.non_ai_agents.fundamentals import FundamentalsAgent
from agents.non_ai_agents.sentiment import SentimentAgent
from agents.non_ai_agents.valuation import ValuationAgent
from agents.non_ai_agents.technicals import TechnicalAgent

from agents.ai_agents.ben_graham import BenGrahamAgent
from agents.ai_agents.charlie_munger import CharlieMungerAgent
from agents.ai_agents.peter_lynch import PeterLynchAgent
from agents.ai_agents.warren_buffett import WarrenBuffettAgent

from agents.risk_manager import RiskManagementAgent
from agents.portfolio_manager import PortfolioManager


def preload_cache(tickers):
    today = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - timedelta(days=50)).strftime("%Y-%m-%d")
    # must be at least 10 years

    for ticker in tickers:
        print(f"Preloading cache for {ticker}...")

        # Prices
        get_prices(ticker, start_date, today)

        # Financial metrics (TTM, latest end date)
        get_financial_metrics(ticker, today)

        # Company news (last 30 days)
        get_company_news(ticker, today, start_date)

    print("✅ Cache preloaded.")


def main():
    tickers = ["AAPL", "MSFT"]
    preload_cache(tickers)

    # Later in the program, calling again will use cache instantly
    # prices = get_prices("AAPL", "2024-06-10", "2024-06-13")  # will not call API again
    # news = get_company_news("AAPL", "2024-06-10")  # will not call API again
    # metrics = get_financial_metrics("AAPL", "2024-06-13")  # will not call API again
    # print(f"Got {len(prices)} prices for AAPL from cache.")
    # print(news[0])

    # agent = FundamentalsAgent(end_date="2024-06-13")
    # agent = SentimentAgent(end_date="2024-06-13")
    # agent = ValuationAgent(end_date="2024-06-13")
    # agent = TechnicalAgent(start_date="2024-01-13", end_date="2024-06-13")

    # agent = BenGrahamAgent(end_date="2024-06-13")
    # agent = CharlieMungerAgent(end_date="2024-06-13")
    # agent = PeterLynchAgent(end_date="2024-06-13")
    # agent = WarrenBuffettAgent(end_date="2024-06-13")

    # agent = RiskManagementAgent(start_date="2024-01-01", end_date="2024-12-31")

    agent = PortfolioManager(
        start_date="2024-01-01", end_date="2024-12-31", tickers=tickers
    )

    # Analyze tickers
    results = agent.analyze(tickers)
    print("Analysis Results:")
    print(results)
    # for ticker, analysis in results.items():
    #    print(f"  {ticker}: {analysis}")


main()
