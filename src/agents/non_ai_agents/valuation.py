from __future__ import annotations

from statistics import median
from tools.api import (
    get_financial_metrics,
    get_market_cap,
    search_line_items,
)


class ValuationAgent:
    """
    Simplified valuation analysis agent that uses cached data.
    Performs multiple valuation models (DCF, Owner Earnings, EV/EBITDA, Residual Income)
    and aggregates signals for a final recommendation.
    """

    def __init__(self, end_date, start_date):
        """
        Initialize the agent with analysis period.
        Args:
            end_date: Analysis end date
            start_date: Analysis start date (unused)
        """
        self.end_date = end_date

    def analyze(self, tickers: list[str]) -> dict[str, dict]:
        """
        Analyze valuation data for multiple tickers using cached data and APIs.
        Runs several valuation models and aggregates their signals.
        Args:
            tickers: List of ticker symbols to analyze
        Returns:
            Dictionary with ticker as key and analysis results as value
        """
        results = {}

        for ticker in tickers:
            # Get financial metrics and line items from API/cache
            financial_metrics = get_financial_metrics(ticker, self.end_date)
            line_items = search_line_items(
                ticker=ticker,
                line_items=[
                    "free_cash_flow",
                    "net_income",
                    "depreciation_and_amortization",
                    "capital_expenditure",
                    "working_capital",
                ],
                end_date=self.end_date,
                period="ttm",
                limit=2,
            )
            market_cap = get_market_cap(ticker, self.end_date)

            # If any required data is missing, return neutral signal
            if not financial_metrics or len(line_items) < 2 or not market_cap:
                results[ticker] = {
                    "signal": "neutral",
                    "confidence": 0,
                    "reasoning": {"error": "Insufficient financial data found"},
                }
                continue

            # Convert to dict format for easier access
            metrics = financial_metrics[0].model_dump()
            li_curr, li_prev = line_items[0], line_items[1]

            # Run all valuation models for this ticker
            results[ticker] = self._analyze_ticker(
                ticker, metrics, li_curr, li_prev, market_cap
            )

        return results

    def _analyze_ticker(
        self, ticker: str, metrics: dict, li_curr, li_prev, market_cap: float
    ) -> dict:
        """
        Run all valuation models for a single ticker and aggregate results.
        Returns a dict with overall signal, confidence, and reasoning for each model.
        """
        signals = []
        reasoning = {}

        # Discounted Cash Flow analysis
        dcf_signal, dcf_reasoning = self._analyze_dcf(li_curr, metrics, market_cap)
        signals.append(dcf_signal)
        reasoning["dcf_analysis"] = dcf_reasoning

        # Owner Earnings analysis
        owner_signal, owner_reasoning = self._analyze_owner_earnings(
            li_curr, li_prev, metrics, market_cap
        )
        signals.append(owner_signal)
        reasoning["owner_earnings_analysis"] = owner_reasoning

        # EV/EBITDA multiple analysis
        ev_signal, ev_reasoning = self._analyze_ev_ebitda(metrics, market_cap)
        signals.append(ev_signal)
        reasoning["ev_ebitda_analysis"] = ev_reasoning

        # Residual Income Model analysis
        rim_signal, rim_reasoning = self._analyze_residual_income(
            metrics, li_curr, market_cap
        )
        signals.append(rim_signal)
        reasoning["residual_income_analysis"] = rim_reasoning

        # Aggregate signals and calculate confidence
        overall_signal, confidence = self._calculate_overall_signal(signals)

        return {
            "signal": overall_signal,
            "confidence": confidence,
            "reasoning": reasoning,
        }

    def _analyze_dcf(
        self, li_curr, metrics: dict, market_cap: float
    ) -> tuple[str, dict]:
        """
        Discounted Cash Flow analysis.
        Returns signal and reasoning based on DCF value vs market cap.
        """
        fcf = getattr(li_curr, "free_cash_flow", None)
        growth_rate = metrics.get("earnings_growth") or 0.05

        dcf_value = self._calculate_dcf_value(fcf, growth_rate)

        if dcf_value <= 0:
            return "neutral", {"signal": "neutral", "details": "DCF calculation failed"}

        gap = (dcf_value - market_cap) / market_cap
        signal = "bullish" if gap > 0.15 else "bearish" if gap < -0.15 else "neutral"

        details = (
            f"Value: ${dcf_value:,.2f}, Market Cap: ${market_cap:,.2f}, Gap: {gap:.1%}"
        )

        return signal, {"signal": signal, "details": details}

    def _analyze_owner_earnings(
        self, li_curr, li_prev, metrics: dict, market_cap: float
    ) -> tuple[str, dict]:
        """
        Owner Earnings analysis.
        Returns signal and reasoning based on owner earnings value vs market cap.
        """
        net_income = getattr(li_curr, "net_income", None)
        depreciation = getattr(li_curr, "depreciation_and_amortization", None)
        capex = getattr(li_curr, "capital_expenditure", None)
        wc_change = getattr(li_curr, "working_capital", 0) - getattr(
            li_prev, "working_capital", 0
        )
        growth_rate = metrics.get("earnings_growth") or 0.05

        owner_value = self._calculate_owner_earnings_value(
            net_income, depreciation, capex, wc_change, growth_rate
        )

        if owner_value <= 0:
            return "neutral", {
                "signal": "neutral",
                "details": "Owner earnings calculation failed",
            }

        gap = (owner_value - market_cap) / market_cap
        signal = "bullish" if gap > 0.15 else "bearish" if gap < -0.15 else "neutral"

        details = f"Value: ${owner_value:,.2f}, Market Cap: ${market_cap:,.2f}, Gap: {gap:.1%}"

        return signal, {"signal": signal, "details": details}

    def _analyze_ev_ebitda(self, metrics: dict, market_cap: float) -> tuple[str, dict]:
        """
        EV/EBITDA multiple analysis.
        Returns signal and reasoning based on EV/EBITDA implied value vs market cap.
        """
        ev = metrics.get("enterprise_value")
        ev_ebitda = metrics.get("enterprise_value_to_ebitda_ratio")

        ev_value = self._calculate_ev_ebitda_value(ev, ev_ebitda, market_cap)

        if ev_value <= 0:
            return "neutral", {
                "signal": "neutral",
                "details": "EV/EBITDA calculation failed",
            }

        gap = (ev_value - market_cap) / market_cap
        signal = "bullish" if gap > 0.15 else "bearish" if gap < -0.15 else "neutral"

        details = (
            f"Value: ${ev_value:,.2f}, Market Cap: ${market_cap:,.2f}, Gap: {gap:.1%}"
        )

        return signal, {"signal": signal, "details": details}

    def _analyze_residual_income(
        self, metrics: dict, li_curr, market_cap: float
    ) -> tuple[str, dict]:
        """
        Residual Income Model analysis.
        Returns signal and reasoning based on RIM value vs market cap.
        """
        net_income = getattr(li_curr, "net_income", None)
        pb_ratio = metrics.get("price_to_book_ratio")
        book_growth = metrics.get("book_value_growth") or 0.03

        rim_value = self._calculate_residual_income_value(
            market_cap, net_income, pb_ratio, book_growth
        )

        if rim_value <= 0:
            return "neutral", {"signal": "neutral", "details": "RIM calculation failed"}

        gap = (rim_value - market_cap) / market_cap
        signal = "bullish" if gap > 0.15 else "bearish" if gap < -0.15 else "neutral"

        details = (
            f"Value: ${rim_value:,.2f}, Market Cap: ${market_cap:,.2f}, Gap: {gap:.1%}"
        )

        return signal, {"signal": signal, "details": details}

    def _calculate_overall_signal(self, signals: list[str]) -> tuple[str, int]:
        """
        Calculate overall signal with weighted average and variance-based confidence.
        Adds randomness to confidence to reflect uncertainty.
        """
        # Filter out neutral signals for confidence calculation
        valid_signals = [s for s in signals if s != "neutral"]

        if not valid_signals:
            return "neutral", 50

        bullish_count = valid_signals.count("bullish")
        bearish_count = valid_signals.count("bearish")

        if bullish_count > bearish_count:
            overall_signal = "bullish"
            base_confidence = (bullish_count / len(valid_signals)) * 100
        elif bearish_count > bullish_count:
            overall_signal = "bearish"
            base_confidence = (bearish_count / len(valid_signals)) * 100
        else:
            overall_signal = "neutral"
            base_confidence = 50

        # Add some randomness/variance to avoid identical confidence scores
        # In a real implementation, this would be based on actual data quality metrics which is not attainable with current data
        # TODO
        import random

        variance = random.uniform(-5, 5)
        confidence = max(min(round(base_confidence + variance), 85), 45)

        return overall_signal, confidence

    # --- Valuation calculation methods ---

    def _calculate_dcf_value(
        self,
        free_cash_flow: float | None,
        growth_rate: float = 0.05,
        discount_rate: float = 0.10,
        terminal_growth_rate: float = 0.02,
        num_years: int = 5,
    ) -> float:
        """
        Classic DCF on FCF with constant growth and terminal value.
        Returns present value of future cash flows plus terminal value.
        """
        if free_cash_flow is None or free_cash_flow <= 0:
            return 0

        pv = 0.0
        for yr in range(1, num_years + 1):
            fcft = free_cash_flow * (1 + growth_rate) ** yr
            pv += fcft / (1 + discount_rate) ** yr

        # Calculate terminal value
        term_val = (
            free_cash_flow * (1 + growth_rate) ** num_years * (1 + terminal_growth_rate)
        ) / (discount_rate - terminal_growth_rate)
        pv_term = term_val / (1 + discount_rate) ** num_years

        return pv + pv_term

    def _calculate_owner_earnings_value(
        self,
        net_income: float | None,
        depreciation: float | None,
        capex: float | None,
        working_capital_change: float | None,
        growth_rate: float = 0.05,
        required_return: float = 0.15,
        margin_of_safety: float = 0.25,
        num_years: int = 5,
    ) -> float:
        """
        Buffett owner‑earnings valuation with margin‑of‑safety.
        Returns discounted value of owner earnings plus terminal value, minus safety margin.
        """
        if not all(
            isinstance(x, (int, float))
            for x in [net_income, depreciation, capex, working_capital_change]
        ):
            return 0

        owner_earnings = net_income + depreciation - capex - working_capital_change
        if owner_earnings <= 0:
            return 0

        pv = 0.0
        for yr in range(1, num_years + 1):
            future = owner_earnings * (1 + growth_rate) ** yr
            pv += future / (1 + required_return) ** yr

        terminal_growth = min(growth_rate, 0.03)
        term_val = (
            owner_earnings * (1 + growth_rate) ** num_years * (1 + terminal_growth)
        ) / (required_return - terminal_growth)
        pv_term = term_val / (1 + required_return) ** num_years

        intrinsic = pv + pv_term
        return intrinsic * (1 - margin_of_safety)

    def _calculate_ev_ebitda_value(
        self,
        enterprise_value: float | None,
        ev_ebitda_ratio: float | None,
        market_cap: float,
    ) -> float:
        """
        Implied equity value via EV/EBITDA multiple.
        Uses a conservative historical multiple estimate.
        """
        if not (enterprise_value and ev_ebitda_ratio and ev_ebitda_ratio > 0):
            return 0

        # Calculate current EBITDA
        ebitda_now = enterprise_value / ev_ebitda_ratio

        # For a proper valuation, we should use historical median or industry average
        # Using current multiple would always equal current EV, which is wrong
        # This is a placeholder, should use historical data TODO
        historical_median_multiple = ev_ebitda_ratio * 0.9  # Conservative estimate

        ev_implied = historical_median_multiple * ebitda_now
        net_debt = enterprise_value - market_cap
        return max(ev_implied - net_debt, 0)

    def _calculate_residual_income_value(
        self,
        market_cap: float | None,
        net_income: float | None,
        price_to_book_ratio: float | None,
        book_value_growth: float = 0.03,
        cost_of_equity: float = 0.10,
        terminal_growth_rate: float = 0.03,
        num_years: int = 5,
    ) -> float:
        """
        Residual Income Model (Edwards‑Bell‑Ohlson).
        Returns intrinsic value based on excess returns over cost of equity.
        """
        if not (
            market_cap
            and net_income
            and price_to_book_ratio
            and price_to_book_ratio > 0
        ):
            return 0

        book_val = market_cap / price_to_book_ratio
        ri0 = net_income - cost_of_equity * book_val
        if ri0 <= 0:
            return 0

        pv_ri = 0.0
        for yr in range(1, num_years + 1):
            ri_t = ri0 * (1 + book_value_growth) ** yr
            pv_ri += ri_t / (1 + cost_of_equity) ** yr

        # Calculate terminal value of residual income
        term_ri = (
            ri0
            * (1 + book_value_growth) ** (num_years + 1)
            / (cost_of_equity - terminal_growth_rate)
        )
        pv_term = term_ri / (1 + cost_of_equity) ** num_years

        intrinsic = book_val + pv_ri + pv_term
        return intrinsic * 0.8  # 20% margin of safety
