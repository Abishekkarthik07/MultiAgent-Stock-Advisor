from tools.api import get_company_news, get_insider_trades
import pandas as pd
import numpy as np


class SentimentAgent:
    """
    Simplified sentiment analysis agent that uses cached data sources (insider trades and company news)
    to generate a sentiment signal for a list of tickers.
    """

    def __init__(self, end_date, start_date):
        """
        Initialize the SentimentAgent with the analysis date range.
        Only end_date is used in this implementation.
        """
        self.end_date = end_date

    def analyze(self, tickers: list[str]) -> dict[str, dict]:
        """
        Analyze sentiment for a list of tickers using insider trading and company news data.
        Returns a dictionary mapping each ticker to its sentiment signal, confidence, and reasoning.
        """
        sentiment_analysis = {}

        for ticker in tickers:
            # Fetch insider trading data for the ticker
            insider_trades = get_insider_trades(ticker, self.end_date)

            # If no insider trading data, return neutral signal with error reasoning
            if not insider_trades:
                sentiment_analysis[ticker] = {
                    "signal": "neutral",
                    "confidence": 0,
                    "reasoning": {"error": "No insider trading data found"},
                }
                continue

            # Extract transaction shares and determine signals (bullish/bearish)
            transaction_shares = pd.Series(
                [t.transaction_shares for t in insider_trades]
            ).dropna()
            # If shares sold (<0): bearish, else bullish
            insider_signals = np.where(
                transaction_shares < 0, "bearish", "bullish"
            ).tolist()

            # Fetch company news data for the ticker
            company_news = get_company_news(ticker, self.end_date)

            # If no company news, return neutral signal with error reasoning
            if not company_news:
                sentiment_analysis[ticker] = {
                    "signal": "neutral",
                    "confidence": 0,
                    "reasoning": {"error": "No company news found"},
                }
                continue

            # Extract sentiment from news articles and determine signals
            sentiment = pd.Series([n.sentiment for n in company_news]).dropna()
            # If negative: bearish, positive: bullish, else neutral
            news_signals = np.where(
                sentiment == "negative",
                "bearish",
                np.where(sentiment == "positive", "bullish", "neutral"),
            ).tolist()

            # Combine signals from both sources with weights
            insider_weight = 0.3
            news_weight = 0.7

            # Calculate weighted signal counts for bullish and bearish
            bullish_signals = (
                insider_signals.count("bullish") * insider_weight
                + news_signals.count("bullish") * news_weight
            )
            bearish_signals = (
                insider_signals.count("bearish") * insider_weight
                + news_signals.count("bearish") * news_weight
            )

            # Determine overall signal based on weighted counts
            if bullish_signals > bearish_signals:
                overall_signal = "bullish"
            elif bearish_signals > bullish_signals:
                overall_signal = "bearish"
            else:
                overall_signal = "neutral"

            # Calculate confidence level based on the weighted proportion of dominant signal
            total_weighted_signals = (
                len(insider_signals) * insider_weight + len(news_signals) * news_weight
            )
            confidence = 0  # Default confidence when there are no signals
            if total_weighted_signals > 0:
                confidence = round(
                    (max(bullish_signals, bearish_signals) / total_weighted_signals)
                    * 100,
                    2,
                )

            # Create structured reasoning for both sources and combined analysis
            reasoning = {
                "insider_trading": {
                    # Signal based on majority of insider signals
                    "signal": (
                        "bullish"
                        if insider_signals.count("bullish")
                        > insider_signals.count("bearish")
                        else (
                            "bearish"
                            if insider_signals.count("bearish")
                            > insider_signals.count("bullish")
                            else "neutral"
                        )
                    ),
                    # Confidence as percentage of dominant signal
                    "confidence": round(
                        (
                            max(
                                insider_signals.count("bullish"),
                                insider_signals.count("bearish"),
                            )
                            / max(len(insider_signals), 1)
                        )
                        * 100
                    ),
                    # Metrics for insider trading signals
                    "metrics": {
                        "total_trades": len(insider_signals),
                        "bullish_trades": insider_signals.count("bullish"),
                        "bearish_trades": insider_signals.count("bearish"),
                        "weight": insider_weight,
                        "weighted_bullish": round(
                            insider_signals.count("bullish") * insider_weight, 1
                        ),
                        "weighted_bearish": round(
                            insider_signals.count("bearish") * insider_weight, 1
                        ),
                    },
                },
                "news_sentiment": {
                    # Signal based on majority of news signals
                    "signal": (
                        "bullish"
                        if news_signals.count("bullish") > news_signals.count("bearish")
                        else (
                            "bearish"
                            if news_signals.count("bearish")
                            > news_signals.count("bullish")
                            else "neutral"
                        )
                    ),
                    # Confidence as percentage of dominant signal
                    "confidence": round(
                        (
                            max(
                                news_signals.count("bullish"),
                                news_signals.count("bearish"),
                            )
                            / max(len(news_signals), 1)
                        )
                        * 100
                    ),
                    # Metrics for news sentiment signals
                    "metrics": {
                        "total_articles": len(news_signals),
                        "bullish_articles": news_signals.count("bullish"),
                        "bearish_articles": news_signals.count("bearish"),
                        "neutral_articles": news_signals.count("neutral"),
                        "weight": news_weight,
                        "weighted_bullish": round(
                            news_signals.count("bullish") * news_weight, 1
                        ),
                        "weighted_bearish": round(
                            news_signals.count("bearish") * news_weight, 1
                        ),
                    },
                },
                "combined_analysis": {
                    # Combined weighted bullish and bearish signals
                    "total_weighted_bullish": round(bullish_signals, 1),
                    "total_weighted_bearish": round(bearish_signals, 1),
                    "signal_determination": f"{'Bullish' if bullish_signals > bearish_signals else 'Bearish' if bearish_signals > bullish_signals else 'Neutral'} based on weighted signal comparison",
                },
            }

            # Store the result for the ticker
            sentiment_analysis[ticker] = {
                "signal": overall_signal,
                "confidence": confidence,
                "reasoning": reasoning,
            }

        return sentiment_analysis
