from datetime import datetime, timedelta
from pprint import pprint
from tools.api import (
    get_prices,
    get_financial_metrics,
    get_company_news,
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

    # agent = FundamentalsAgent(start_date="2024-01-01", end_date="2024-12-31")
    # agent = SentimentAgent(start_date="2024-01-01", end_date="2024-12-31")
    # agent = ValuationAgent(start_date="2024-01-01", end_date="2024-12-31")
    # agent = TechnicalAgent(start_date="2024-01-13", start_date="2024-01-01", end_date="2024-12-31")

    # agent = BenGrahamAgent(start_date="2024-01-01", end_date="2024-12-31")
    agent = CharlieMungerAgent(start_date="2024-01-01", end_date="2024-12-31")
    # agent = PeterLynchAgent(start_date="2024-01-01", end_date="2024-12-31")
    # agent = WarrenBuffettAgent(start_date="2024-01-01", end_date="2024-12-31")

    # agent = RiskManagementAgent(start_date="2024-01-01", end_date="2024-12-31")

    # Analyze tickers
    results = agent.analyze(tickers)
    print("Analysis Results:")

    for ticker, analysis in results.items():
        print(f"  {ticker}: {analysis}")


main()
