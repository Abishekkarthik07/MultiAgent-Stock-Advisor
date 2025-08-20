import os, json, logging
from datetime import datetime
from langchain_core.prompts import ChatPromptTemplate

from data.models import PortfolioManagerOutput

from agents.non_ai_agents.fundamentals import FundamentalsAgent
from agents.non_ai_agents.sentiment import SentimentAgent
from agents.non_ai_agents.valuation import ValuationAgent
from agents.non_ai_agents.technicals import TechnicalAgent

from agents.ai_agents.ben_graham import BenGrahamAgent
from agents.ai_agents.charlie_munger import CharlieMungerAgent
from agents.ai_agents.peter_lynch import PeterLynchAgent
from agents.ai_agents.warren_buffett import WarrenBuffettAgent

from agents.risk_manager import RiskManagementAgent

from tools.llm import call_deepseek_portfolio


log_dir = os.path.join(os.path.dirname(__file__), "..", "logs")
os.makedirs(log_dir, exist_ok=True)

log_file = os.path.join(
    log_dir, f"portfolio_manager_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
)

logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


class PortfolioManager:

    def __init__(
        self, start_date, end_date, tickers, portfolioFileName="portfolio.json"
    ):
        self.portfolioFileName = portfolioFileName
        self.portfolio = self.load_portfolio()
        self.analyst_signals = self.load_analyst_signals(start_date, end_date, tickers)
        self.start_date = start_date
        self.end_date = end_date
        self.tickers = tickers

    def load_portfolio(self):
        portfolio_path = os.path.join(
            os.path.dirname(__file__), "..", "data", self.portfolioFileName
        )
        with open(portfolio_path, "r") as f:
            return json.load(f)

    def load_analyst_signals(self, start_date, end_date, tickers):
        analyst_signals = {}
        agents = [
            ("ben_graham", BenGrahamAgent),
            ("charlie_munger", CharlieMungerAgent),
            ("peter_lynch", PeterLynchAgent),
            ("warren_buffett", WarrenBuffettAgent),
            ("fundamentals", FundamentalsAgent),
            ("sentiment", SentimentAgent),
            ("technicals", TechnicalAgent),
            ("valuation", ValuationAgent),
            ("risk", RiskManagementAgent),
        ]

        for name, AgentClass in agents:
            try:
                if name == "risk":
                    agent = AgentClass(
                        start_date=start_date,
                        end_date=end_date,
                        portfolioFileName=self.portfolioFileName,
                    )
                else:
                    agent = AgentClass(end_date=end_date, start_date=start_date)
                output = agent.analyze(tickers)
                analyst_signals[name] = output
                logger.info(
                    f"✅ Agent {name} output:\n{json.dumps(output, indent=2, default=str)}"
                )
            except Exception as e:
                logger.error(f"❌ Error in agent {name}: {e}", exc_info=True)

        return analyst_signals

    def analyze(self) -> PortfolioManagerOutput:
        position_limits = {}
        current_prices = {}
        max_shares = {}
        signals_by_ticker = {}
        for ticker in self.tickers:

            # Get position limits and current prices for the ticker
            risk_data = self.analyst_signals.get("risk", {}).get(ticker, {})
            position_limits[ticker] = risk_data.get("remaining_position_limit", 0)
            current_prices[ticker] = risk_data.get("current_price", 0)

            # Calculate maximum shares allowed based on position limit and price
            if current_prices[ticker] > 0:
                max_shares[ticker] = int(
                    position_limits[ticker] / current_prices[ticker]
                )
            else:
                max_shares[ticker] = 0

            # Get signals for the ticker
            ticker_signals = {}
            for agent, signals in self.analyst_signals.items():
                if agent != "risk" and ticker in signals:
                    signal_data = signals[ticker]
                    if "signal" in signal_data and "confidence" in signal_data:
                        ticker_signals[agent] = {
                            "signal": signal_data["signal"],
                            "confidence": signal_data["confidence"],
                        }
                    else:
                        ticker_signals[agent] = signal_data
            signals_by_ticker[ticker] = ticker_signals

        # Generate the trading decision
        result = generate_trading_decision(
            tickers=self.tickers,
            signals_by_ticker=signals_by_ticker,
            current_prices=current_prices,
            max_shares=max_shares,
            portfolio=self.portfolio,
        )

        return result


def generate_trading_decision(
    tickers: list[str],
    signals_by_ticker: dict[str, dict],
    current_prices: dict[str, float],
    max_shares: dict[str, int],
    portfolio: dict[str, float],
) -> PortfolioManagerOutput:
    """Attempts to get a decision from the LLM with retry logic"""
    # Create the prompt template
    template = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """You are a portfolio manager making final trading decisions based on multiple tickers.

              IMPORTANT: You are managing an existing portfolio with current positions. The portfolio_positions shows:
              - "long": number of shares currently held long
              - "short": number of shares currently held short
              - "long_cost_basis": average price paid for long shares
              - "short_cost_basis": average price received for short shares
              
              Trading Rules:
              - For long positions:
                * Only buy if you have available cash
                * Only sell if you currently hold long shares of that ticker
                * Sell quantity must be ≤ current long position shares
                * Buy quantity must be ≤ max_shares for that ticker
              
              - For short positions:
                * Only short if you have available margin (position value × margin requirement)
                * Only cover if you currently have short shares of that ticker
                * Cover quantity must be ≤ current short position shares
                * Short quantity must respect margin requirements
              
              - The max_shares values are pre-calculated to respect position limits
              - Consider both long and short opportunities based on signals
              - Maintain appropriate risk management with both long and short exposure

              Available Actions:
              - "buy": Open or add to long position
              - "sell": Close or reduce long position (only if you currently hold long shares)
              - "short": Open or add to short position
              - "cover": Close or reduce short position (only if you currently hold short shares)
              - "hold": Maintain current position without any changes (quantity should be 0 for hold)

              Inputs:
              - signals_by_ticker: dictionary of ticker → signals
              - max_shares: maximum shares allowed per ticker
              - portfolio_cash: current cash in portfolio
              - portfolio_positions: current positions (both long and short)
              - current_prices: current prices for each ticker
              - margin_requirement: current margin requirement for short positions (e.g., 0.5 means 50%)
              - total_margin_used: total margin currently in use
              """,
            ),
            (
                "human",
                """Based on the team's analysis, make your trading decisions for each ticker.

              Here are the signals by ticker:
              {signals_by_ticker}

              Current Prices:
              {current_prices}

              Maximum Shares Allowed For Purchases:
              {max_shares}

              Portfolio Cash: {portfolio_cash}
              Current Positions: {portfolio_positions}
              Current Margin Requirement: {margin_requirement}
              Total Margin Used: {total_margin_used}

              IMPORTANT DECISION RULES:
              - If you currently hold LONG shares of a ticker (long > 0), you can:
                * HOLD: Keep your current position (quantity = 0)
                * SELL: Reduce/close your long position (quantity = shares to sell)
                * BUY: Add to your long position (quantity = additional shares to buy)
                
              - If you currently hold SHORT shares of a ticker (short > 0), you can:
                * HOLD: Keep your current position (quantity = 0)
                * COVER: Reduce/close your short position (quantity = shares to cover)
                * SHORT: Add to your short position (quantity = additional shares to short)
                
              - If you currently hold NO shares of a ticker (long = 0, short = 0), you can:
                * HOLD: Stay out of the position (quantity = 0)
                * BUY: Open a new long position (quantity = shares to buy)
                * SHORT: Open a new short position (quantity = shares to short)

              Output strictly in JSON with the following structure:
              {{
                "decisions": {{
                  "TICKER1": {{
                    "action": "buy/sell/short/cover/hold",
                    "quantity": integer,
                    "confidence": float between 0 and 100,
                    "reasoning": "string explaining your decision considering current position"
                  }},
                  "TICKER2": {{
                    ...
                  }},
                  ...
                }}
              }}
              """,
            ),
        ]
    )

    # Generate the prompt
    prompt_data = {
        "signals_by_ticker": json.dumps(signals_by_ticker, indent=2),
        "current_prices": json.dumps(current_prices, indent=2),
        "max_shares": json.dumps(max_shares, indent=2),
        "portfolio_cash": f"{portfolio.get('cash', 0):.2f}",
        "portfolio_positions": json.dumps(portfolio.get("positions", {}), indent=2),
        "margin_requirement": f"{portfolio.get('margin_requirement', 0):.2f}",
        "total_margin_used": f"{portfolio.get('margin_used', 0):.2f}",
    }

    messages = template.invoke(prompt_data).to_messages()

    role_map = {
        "human": "user",
        "ai": "assistant",
        "system": "system",
    }

    # Convert to DeepSeek format
    formatted_messages = [
        {"role": role_map.get(m.type, "user"), "content": m.content} for m in messages
    ]

    logger.info(
        "📤 Prompt sent to DeepSeek:\n%s", json.dumps(formatted_messages, indent=2)
    )

    result = call_deepseek_portfolio(messages=formatted_messages)

    # log the PortfolioManagerOutput object
    try:
        logger.info(
            "📥 PortfolioManagerOutput received:\n%s",
            json.dumps(result.model_dump(), indent=2),
        )
    except Exception:
        logger.warning(
            "Could not serialize PortfolioManagerOutput, logging raw object."
        )
        logger.info(str(result))

    return result
