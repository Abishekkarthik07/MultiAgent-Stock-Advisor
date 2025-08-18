from __future__ import annotations

import math
import pandas as pd
import numpy as np
from tools.api import get_prices, prices_to_df


def safe_float(value, default=0.0):
    """
    Safely convert a value to float, handling NaN cases and exceptions.
    Used for robust calculations in technical indicators.
    """
    try:
        if pd.isna(value) or np.isnan(value):
            return default
        return float(value)
    except (ValueError, TypeError, OverflowError):
        return default


class TechnicalAgent:
    """
    Simplified technical analysis agent that uses cached price and volume data
    to generate technical signals for a list of tickers.
    """

    def __init__(self, start_date, end_date):
        """
        Initialize the TechnicalAgent with the analysis date range.
        """
        self.start_date = start_date
        self.end_date = end_date

    def analyze(self, tickers: list[str]) -> dict[str, dict]:
        """
        Analyze technical data for multiple tickers using cached price and volume data.
        Returns a dictionary mapping each ticker to its technical signal, confidence, and reasoning.
        """
        results = {}

        for ticker in tickers:
            # Get price data from API/cache
            prices = get_prices(
                ticker=ticker,
                start_date=self.start_date,
                end_date=self.end_date,
            )

            # If no price data, return neutral signal with error reasoning
            if not prices:
                results[ticker] = {
                    "signal": "neutral",
                    "confidence": 0,
                    "reasoning": {"error": "No price data found"},
                }
                continue

            # Convert to DataFrame for analysis
            prices_df = prices_to_df(prices)

            # Require sufficient data (50 days) for technical calculations
            if len(prices_df) < 50:
                results[ticker] = {
                    "signal": "neutral",
                    "confidence": 0,
                    "reasoning": {"error": "Insufficient price data"},
                }
                continue

            # Analyze the ticker using technical indicators
            results[ticker] = self._analyze_ticker(ticker, prices_df)

        return results

    def _analyze_ticker(self, ticker: str, prices_df: pd.DataFrame) -> dict:
        """
        Analyze a single ticker's technical data using multiple technical strategies.
        Returns a dictionary with signal, confidence, and detailed reasoning.
        """
        signals = []
        reasoning = {}

        # Trend following analysis (EMAs, ADX)
        trend_signal, trend_reasoning = self._analyze_trend(prices_df)
        signals.append(trend_signal)
        reasoning["trend_following"] = trend_reasoning

        # Mean reversion analysis (z-score, Bollinger Bands, RSI)
        mean_reversion_signal, mean_reversion_reasoning = self._analyze_mean_reversion(
            prices_df
        )
        signals.append(mean_reversion_signal)
        reasoning["mean_reversion"] = mean_reversion_reasoning

        # Momentum analysis (returns, volume)
        momentum_signal, momentum_reasoning = self._analyze_momentum(prices_df)
        signals.append(momentum_signal)
        reasoning["momentum"] = momentum_reasoning

        # Volatility regime analysis (historical vol, ATR)
        volatility_signal, volatility_reasoning = self._analyze_volatility(prices_df)
        signals.append(volatility_signal)
        reasoning["volatility"] = volatility_reasoning

        # Statistical arbitrage analysis (skew, kurtosis, Hurst exponent)
        stat_arb_signal, stat_arb_reasoning = self._analyze_statistical_arbitrage(
            prices_df
        )
        signals.append(stat_arb_signal)
        reasoning["statistical_arbitrage"] = stat_arb_reasoning

        # Combine signals and confidences for overall result
        signals_with_conf = [
            (trend_signal, trend_reasoning["confidence"]),
            (mean_reversion_signal, mean_reversion_reasoning["confidence"]),
            (momentum_signal, momentum_reasoning["confidence"]),
            (volatility_signal, volatility_reasoning["confidence"]),
            (stat_arb_signal, stat_arb_reasoning["confidence"]),
        ]
        overall_signal, confidence = self._calculate_overall_signal(signals_with_conf)

        return {
            "signal": overall_signal,
            "confidence": confidence,
            "reasoning": reasoning,
        }

    def _analyze_trend(self, prices_df: pd.DataFrame) -> tuple[str, dict]:
        """
        Trend following analysis using Exponential Moving Averages (EMAs) and Average Directional Index (ADX).
        Determines bullish, bearish, or neutral signal based on short and medium-term trends and ADX strength.
        """
        ema_8 = self._calculate_ema(prices_df, 8)
        ema_21 = self._calculate_ema(prices_df, 21)
        ema_55 = self._calculate_ema(prices_df, 55)

        adx_data = self._calculate_adx(prices_df, 14)
        adx = adx_data["adx"].iloc[-1] if len(adx_data) > 0 else 20

        short_trend = ema_8.iloc[-1] > ema_21.iloc[-1]
        medium_trend = ema_21.iloc[-1] > ema_55.iloc[-1]

        trend_strength = min(adx / 100.0, 1.0)

        # Signal logic based on EMAs and ADX
        if short_trend and medium_trend:
            signal = "bullish"
            confidence = trend_strength
        elif not short_trend and not medium_trend:
            signal = "bearish"
            confidence = trend_strength
        else:
            signal = "neutral"
            confidence = 0.5

        details = f"ADX: {adx:.1f}, EMA8: ${ema_8.iloc[-1]:.2f}, EMA21: ${ema_21.iloc[-1]:.2f}"

        return signal, {
            "signal": signal,
            "confidence": round(confidence * 100),
            "details": details,
        }

    def _analyze_mean_reversion(self, prices_df: pd.DataFrame) -> tuple[str, dict]:
        """
        Mean reversion analysis using z-score, Bollinger Bands, and RSI.
        Looks for extreme price deviations and oversold/overbought conditions.
        """
        ma_50 = prices_df["close"].rolling(window=50).mean()
        std_50 = prices_df["close"].rolling(window=50).std()
        z_score = (prices_df["close"] - ma_50) / std_50

        bb_upper, bb_lower = self._calculate_bollinger_bands(prices_df)
        rsi = self._calculate_rsi(prices_df, 14)

        current_price = prices_df["close"].iloc[-1]
        bb_position = (current_price - bb_lower.iloc[-1]) / (
            bb_upper.iloc[-1] - bb_lower.iloc[-1]
        )

        current_z = z_score.iloc[-1]
        current_rsi = rsi.iloc[-1]

        # Signal logic for mean reversion
        if current_z < -2 and bb_position < 0.2 and current_rsi < 30:
            signal = "bullish"
            confidence = min(abs(current_z) / 4, 1.0)
        elif current_z > 2 and bb_position > 0.8 and current_rsi > 70:
            signal = "bearish"
            confidence = min(abs(current_z) / 4, 1.0)
        else:
            signal = "neutral"
            confidence = 0.5

        details = f"Z-Score: {current_z:.2f}, BB Position: {bb_position:.2f}, RSI: {current_rsi:.1f}"

        return signal, {
            "signal": signal,
            "confidence": round(confidence * 100),
            "details": details,
        }

    def _analyze_momentum(self, prices_df: pd.DataFrame) -> tuple[str, dict]:
        """
        Momentum analysis using returns over multiple timeframes and volume confirmation.
        Looks for sustained price movement and volume support.
        """
        returns = prices_df["close"].pct_change()

        mom_1m = returns.rolling(21).sum().iloc[-1]
        mom_3m = returns.rolling(63).sum().iloc[-1] if len(prices_df) >= 63 else 0
        mom_6m = returns.rolling(126).sum().iloc[-1] if len(prices_df) >= 126 else 0

        # Volume momentum
        volume_ma = prices_df["volume"].rolling(21).mean()
        volume_momentum = (prices_df["volume"] / volume_ma).iloc[-1]

        # Calculate weighted momentum score
        weights = [0.4, 0.3, 0.3] if len(prices_df) >= 126 else [0.7, 0.3, 0.0]
        momentum_score = weights[0] * mom_1m + weights[1] * mom_3m + weights[2] * mom_6m

        volume_confirmation = volume_momentum > 1.0

        # Signal logic for momentum
        if momentum_score > 0.05 and volume_confirmation:
            signal = "bullish"
            confidence = min(abs(momentum_score) * 5, 1.0)
        elif momentum_score < -0.05 and volume_confirmation:
            signal = "bearish"
            confidence = min(abs(momentum_score) * 5, 1.0)
        else:
            signal = "neutral"
            confidence = 0.5

        details = f"1M Mom: {mom_1m:.2%}, 3M Mom: {mom_3m:.2%}, Vol Mom: {volume_momentum:.2f}"

        return signal, {
            "signal": signal,
            "confidence": round(confidence * 100),
            "details": details,
        }

    def _analyze_volatility(self, prices_df: pd.DataFrame) -> tuple[str, dict]:
        """
        Volatility analysis for regime detection using historical volatility, z-score, and ATR.
        Detects high or low volatility regimes and their implications.
        """
        returns = prices_df["close"].pct_change()

        hist_vol = returns.rolling(21).std() * math.sqrt(252)
        vol_ma = hist_vol.rolling(63).mean() if len(hist_vol) >= 63 else hist_vol.mean()
        vol_regime = (hist_vol / vol_ma).iloc[-1]

        # Volatility z-score
        vol_std = hist_vol.rolling(63).std() if len(hist_vol) >= 63 else hist_vol.std()
        vol_z_score = (
            ((hist_vol.iloc[-1] - vol_ma.iloc[-1]) / vol_std.iloc[-1])
            if vol_std.iloc[-1] > 0
            else 0
        )

        # ATR ratio
        atr = self._calculate_atr(prices_df)
        atr_ratio = (atr / prices_df["close"]).iloc[-1]

        # Signal logic for volatility regime
        if vol_regime < 0.8 and vol_z_score < -1:
            signal = "bullish"  # Low vol regime
            confidence = min(abs(vol_z_score) / 3, 1.0)
        elif vol_regime > 1.2 and vol_z_score > 1:
            signal = "bearish"  # High vol regime
            confidence = min(abs(vol_z_score) / 3, 1.0)
        else:
            signal = "neutral"
            confidence = 0.5

        details = f"Vol Regime: {vol_regime:.2f}, Vol Z-Score: {vol_z_score:.2f}, ATR Ratio: {atr_ratio:.3f}"

        return signal, {
            "signal": signal,
            "confidence": round(confidence * 100),
            "details": details,
        }

    def _analyze_statistical_arbitrage(
        self, prices_df: pd.DataFrame
    ) -> tuple[str, dict]:
        """
        Statistical arbitrage analysis using rolling skewness, kurtosis, and Hurst exponent.
        Detects non-random price behavior and statistical anomalies.
        """
        returns = prices_df["close"].pct_change()

        # Calculate rolling statistics
        skew = returns.rolling(63).skew().iloc[-1] if len(returns) >= 63 else 0
        kurt = returns.rolling(63).kurt().iloc[-1] if len(returns) >= 63 else 0

        # Simplified Hurst exponent calculation
        hurst = self._calculate_hurst_exponent(prices_df["close"])

        # Signal logic for statistical arbitrage
        if hurst < 0.4 and skew > 1:
            signal = "bullish"
            confidence = (0.5 - hurst) * 2
        elif hurst < 0.4 and skew < -1:
            signal = "bearish"
            confidence = (0.5 - hurst) * 2
        else:
            signal = "neutral"
            confidence = 0.5

        details = f"Hurst: {hurst:.3f}, Skewness: {skew:.2f}, Kurtosis: {kurt:.2f}"

        return signal, {
            "signal": signal,
            "confidence": round(confidence * 100),
            "details": details,
        }

    def _calculate_overall_signal(
        self, signals_with_confidence: list[tuple[str, int]]
    ) -> tuple[str, int]:
        """
        Combine individual strategy signals and confidences into an overall technical signal.
        Uses weighted sum and confidence scaling.
        """
        weights = [0.25, 0.20, 0.25, 0.15, 0.15]  # same order as strategies
        signal_values = {"bullish": 1, "neutral": 0, "bearish": -1}

        weighted_sum = 0
        for (signal, conf), weight in zip(signals_with_confidence, weights):
            weighted_sum += (
                signal_values[signal] * (conf / 100) * weight
            )  # now using confidence

        if weighted_sum > 0.1:
            overall_signal = "bullish"
        elif weighted_sum < -0.1:
            overall_signal = "bearish"
        else:
            overall_signal = "neutral"

        confidence = round(abs(weighted_sum) * 100)  # scale to %
        confidence = max(min(confidence, 85), 15)  # cap confidence between 15% and 85%

        return overall_signal, confidence

    # Technical indicator calculation methods
    def _calculate_ema(self, df: pd.DataFrame, window: int) -> pd.Series:
        """
        Calculate Exponential Moving Average (EMA) for the given window.
        Used in trend following analysis.
        """
        return df["close"].ewm(span=window, adjust=False).mean()

    def _calculate_rsi(self, prices_df: pd.DataFrame, period: int = 14) -> pd.Series:
        """
        Calculate Relative Strength Index (RSI) for the given period.
        Used in mean reversion analysis.
        """
        delta = prices_df["close"].diff()
        gain = (delta.where(delta > 0, 0)).fillna(0)
        loss = (-delta.where(delta < 0, 0)).fillna(0)
        avg_gain = gain.rolling(window=period).mean()
        avg_loss = loss.rolling(window=period).mean()
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        return rsi

    def _calculate_bollinger_bands(
        self, prices_df: pd.DataFrame, window: int = 20
    ) -> tuple[pd.Series, pd.Series]:
        """
        Calculate Bollinger Bands (upper and lower) for the given window.
        Used in mean reversion analysis.
        """
        sma = prices_df["close"].rolling(window).mean()
        std_dev = prices_df["close"].rolling(window).std()
        upper_band = sma + (std_dev * 2)
        lower_band = sma - (std_dev * 2)
        return upper_band, lower_band

    def _calculate_adx(self, df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """
        Calculate Average Directional Index (ADX) for trend strength detection.
        Returns ADX and directional indicators (+DI, -DI).
        """
        try:
            # Calculate True Range
            df = df.copy()
            df["high_low"] = df["high"] - df["low"]
            df["high_close"] = abs(df["high"] - df["close"].shift())
            df["low_close"] = abs(df["low"] - df["close"].shift())
            df["tr"] = df[["high_low", "high_close", "low_close"]].max(axis=1)

            # Calculate Directional Movement
            df["up_move"] = df["high"] - df["high"].shift()
            df["down_move"] = df["low"].shift() - df["low"]

            df["plus_dm"] = np.where(
                (df["up_move"] > df["down_move"]) & (df["up_move"] > 0),
                df["up_move"],
                0,
            )
            df["minus_dm"] = np.where(
                (df["down_move"] > df["up_move"]) & (df["down_move"] > 0),
                df["down_move"],
                0,
            )

            # Calculate ADX
            atr = df["tr"].ewm(span=period).mean()
            df["+di"] = 100 * (df["plus_dm"].ewm(span=period).mean() / atr)
            df["-di"] = 100 * (df["minus_dm"].ewm(span=period).mean() / atr)

            dx = 100 * abs(df["+di"] - df["-di"]) / (df["+di"] + df["-di"])
            df["adx"] = dx.ewm(span=period).mean()

            return df[["adx", "+di", "-di"]].fillna(
                20
            )  # Default ADX of 20 for NaN values
        except:
            # Return default values if calculation fails
            return pd.DataFrame(
                {"adx": [20] * len(df), "+di": [20] * len(df), "-di": [20] * len(df)}
            )

    def _calculate_atr(self, df: pd.DataFrame, period: int = 14) -> pd.Series:
        """
        Calculate Average True Range (ATR) for the given period.
        Used in volatility analysis.
        """
        try:
            high_low = df["high"] - df["low"]
            high_close = abs(df["high"] - df["close"].shift())
            low_close = abs(df["low"] - df["close"].shift())

            ranges = pd.concat([high_low, high_close, low_close], axis=1)
            true_range = ranges.max(axis=1)

            return (
                true_range.rolling(period).mean().fillna(df["close"] * 0.02)
            )  # Default 2% of price
        except:
            return df["close"] * 0.02  # Default 2% of closing price

    def _calculate_hurst_exponent(
        self, price_series: pd.Series, max_lag: int = 20
    ) -> float:
        """
        Calculate Hurst Exponent for trend vs mean reversion detection.
        Used in statistical arbitrage analysis.
        """
        try:
            if len(price_series) < max_lag:
                max_lag = len(price_series) // 2

            lags = range(2, min(max_lag, len(price_series)))
            if not lags:
                return 0.5

            tau = []
            for lag in lags:
                diff = np.subtract(
                    price_series[lag:].values, price_series[:-lag].values
                )
                tau.append(max(1e-8, np.sqrt(np.std(diff))))

            if len(tau) < 2:
                return 0.5

            reg = np.polyfit(np.log(lags), np.log(tau), 1)
            return max(0.1, min(0.9, reg[0]))  # Bound between 0.1 and 0.9
        except:
            return 0.5  # Default to random walk if calculation fails
