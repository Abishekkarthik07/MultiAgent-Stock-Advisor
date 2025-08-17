from tools.api import get_prices, prices_to_df
import os
import json
import numpy as np
import pandas as pd


class RiskManagementAgent:
    """Risk Management Agent that calculates position limits based on volatility-adjusted risk factors."""

    def __init__(self, start_date, end_date):
        self.portfolio = self.load_portfolio()
        self.start_date = start_date
        self.end_date = end_date

    def load_portfolio(self):
        portfolio_path = os.path.join(
            os.path.dirname(__file__), "..", "data", "portfolio.json"
        )
        with open(portfolio_path, "r") as f:
            return json.load(f)

    def analyze(self, tickers: list[str]) -> dict[str, dict]:
        # Implement analysis logic here
        risk_analysis = {}
        current_prices = {}  # Store prices here to avoid redundant API calls
        volatility_data = {}  # Store volatility metrics

        # First, fetch prices and calculate volatility for all relevant tickers
        all_tickers = set(tickers) | set(self.portfolio.get("positions", {}).keys())

        for ticker in all_tickers:

            prices = get_prices(
                ticker=ticker, start_date=self.start_date, end_date=self.end_date
            )

            if not prices:
                volatility_data[ticker] = {
                    "daily_volatility": 0.05,  # Default fallback volatility (5% daily)
                    "annualized_volatility": 0.05 * np.sqrt(252),
                    "volatility_percentile": 100,  # Assume high risk if no data
                    "data_points": 0,
                }
                continue

            prices_df = prices_to_df(prices)

            if not prices_df.empty and len(prices_df) > 1:
                current_price = prices_df["close"].iloc[-1]
                current_prices[ticker] = current_price

                # Calculate volatility metrics
                volatility_metrics = calculate_volatility_metrics(prices_df)
                volatility_data[ticker] = volatility_metrics

            else:
                # fallback
                current_prices[ticker] = 0
                volatility_data[ticker] = {
                    "daily_volatility": 0.05,
                    "annualized_volatility": 0.05 * np.sqrt(252),
                    "volatility_percentile": 100,
                    "data_points": len(prices_df) if not prices_df.empty else 0,
                }

        # Calculate total portfolio value based on current market prices (Net Liquidation Value)
        total_portfolio_value = self.portfolio.get("cash", 0.0)

        for ticker, position in self.portfolio.get("positions", {}).items():
            if ticker in current_prices:
                # Add market value of long positions
                total_portfolio_value += (
                    position.get("long", 0) * current_prices[ticker]
                )
                # Subtract market value of short positions
                total_portfolio_value -= (
                    position.get("short", 0) * current_prices[ticker]
                )

        # Calculate volatility-adjusted risk limits for each ticker
        for ticker in tickers:

            if ticker not in current_prices or current_prices[ticker] <= 0:
                risk_analysis[ticker] = {
                    "remaining_position_limit": 0.0,
                    "current_price": 0.0,
                    "reasoning": {"error": "Missing price data for risk calculation"},
                }
                continue

            current_price = current_prices[ticker]
            vol_data = volatility_data.get(ticker, {})

            # Calculate current market value of this position
            position = self.portfolio.get("positions", {}).get(ticker, {})
            long_value = position.get("long", 0) * current_price
            short_value = position.get("short", 0) * current_price
            current_position_value = abs(
                long_value - short_value
            )  # Use absolute exposure

            # Calculate volatility-adjusted position limit
            vol_adjusted_limit = calculate_volatility_adjusted_limit(
                vol_data.get("annualized_volatility", 0.25)
            )

            position_limit = total_portfolio_value * vol_adjusted_limit

            # Calculate remaining limit for this position
            remaining_position_limit = position_limit - current_position_value

            # Ensure we don't exceed available cash
            max_position_size = min(
                remaining_position_limit, self.portfolio.get("cash", 0)
            )

            risk_analysis[ticker] = {
                "remaining_position_limit": float(max_position_size),
                "current_price": float(current_price),
                "volatility_metrics": {
                    "daily_volatility": float(vol_data.get("daily_volatility", 0.05)),
                    "annualized_volatility": float(
                        vol_data.get("annualized_volatility", 0.25)
                    ),
                    "volatility_percentile": float(
                        vol_data.get("volatility_percentile", 100)
                    ),
                    "data_points": int(vol_data.get("data_points", 0)),
                },
                "reasoning": {
                    "portfolio_value": float(total_portfolio_value),
                    "current_position_value": float(current_position_value),
                    "base_position_limit_pct": float(vol_adjusted_limit),
                    "position_limit": float(position_limit),
                    "remaining_limit": float(remaining_position_limit),
                    "available_cash": float(self.portfolio.get("cash", 0)),
                    "risk_adjustment": f"Volatility-based limit: {vol_adjusted_limit:.1%} (vs 20% baseline)",
                },
            }

        return risk_analysis


def calculate_volatility_metrics(
    prices_df: pd.DataFrame, lookback_days: int = 60
) -> dict:
    """Calculate comprehensive volatility metrics from price data."""
    if len(prices_df) < 2:
        return {
            "daily_volatility": 0.05,
            "annualized_volatility": 0.05 * np.sqrt(252),
            "volatility_percentile": 100,
            "data_points": len(prices_df),
        }

    # Calculate daily returns
    daily_returns = prices_df["close"].pct_change().dropna()

    if len(daily_returns) < 2:
        return {
            "daily_volatility": 0.05,
            "annualized_volatility": 0.05 * np.sqrt(252),
            "volatility_percentile": 100,
            "data_points": len(daily_returns),
        }

    # Use the most recent lookback_days for volatility calculation
    recent_returns = daily_returns.tail(min(lookback_days, len(daily_returns)))

    # Calculate volatility metrics
    daily_vol = recent_returns.std()
    annualized_vol = daily_vol * np.sqrt(252)  # Annualize assuming 252 trading days

    # Calculate percentile rank of recent volatility vs historical volatility
    if len(daily_returns) >= 30:  # Need sufficient history for percentile calculation
        # Calculate 30-day rolling volatility for the full history
        rolling_vol = daily_returns.rolling(window=30).std().dropna()
        if len(rolling_vol) > 0:
            # Compare current volatility against historical rolling volatilities
            current_vol_percentile = (rolling_vol <= daily_vol).mean() * 100
        else:
            current_vol_percentile = 50  # Default to median
    else:
        current_vol_percentile = 50  # Default to median if insufficient data

    return {
        "daily_volatility": float(daily_vol) if not np.isnan(daily_vol) else 0.025,
        "annualized_volatility": (
            float(annualized_vol) if not np.isnan(annualized_vol) else 0.25
        ),
        "volatility_percentile": (
            float(current_vol_percentile)
            if not np.isnan(current_vol_percentile)
            else 50.0
        ),
        "data_points": len(recent_returns),
    }


def calculate_volatility_adjusted_limit(annualized_volatility: float) -> float:
    """
    Calculate position limit as percentage of portfolio based on volatility.

    Logic:
    - Low volatility (<15%): Up to 25% allocation
    - Medium volatility (15-30%): 15-20% allocation
    - High volatility (>30%): 10-15% allocation
    - Very high volatility (>50%): Max 10% allocation
    """
    base_limit = 0.20  # 20% baseline

    if annualized_volatility < 0.15:  # Low volatility
        # Allow higher allocation for stable stocks
        vol_multiplier = 1.25  # Up to 25%
    elif annualized_volatility < 0.30:  # Medium volatility
        # Standard allocation with slight adjustment based on volatility
        vol_multiplier = 1.0 - (annualized_volatility - 0.15) * 0.5  # 20% -> 12.5%
    elif annualized_volatility < 0.50:  # High volatility
        # Reduce allocation significantly
        vol_multiplier = 0.75 - (annualized_volatility - 0.30) * 0.5  # 15% -> 5%
    else:  # Very high volatility (>50%)
        # Minimum allocation for very risky stocks
        vol_multiplier = 0.50  # Max 10%

    # Apply bounds to ensure reasonable limits
    vol_multiplier = max(0.25, min(1.25, vol_multiplier))  # 5% to 25% range

    return base_limit * vol_multiplier
