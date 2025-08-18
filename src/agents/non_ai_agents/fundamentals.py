from tools.api import get_financial_metrics


# FundamentalsAgent performs basic fundamental analysis using cached financial data
class FundamentalsAgent:
    """Simplified fundamentals analysis agent that uses cached data."""

    def __init__(self, end_date, start_date):
        # Only end_date is used for fetching metrics
        self.end_date = end_date

    def analyze(self, tickers: list[str]) -> dict[str, dict]:
        """
        Analyze fundamental data for multiple tickers using cached data.
        Returns a dictionary mapping ticker to analysis results.
        """
        results = {}

        for ticker in tickers:
            financial_metrics = get_financial_metrics(ticker, self.end_date)

            if not financial_metrics:
                # If no data, return neutral signal with error
                results[ticker] = {
                    "signal": "neutral",
                    "confidence": 0,
                    "reasoning": {"error": "No financial metrics found"},
                }
                continue

            # Use the most recent metrics
            metrics = financial_metrics[0].model_dump()

            # Analyze the ticker's metrics
            results[ticker] = self._analyze_ticker(ticker, metrics)

        return results

    def _analyze_ticker(self, ticker: str, metrics: dict) -> dict:
        """
        Analyze a single ticker's fundamental data by combining multiple signals.
        Returns a dictionary with overall signal, confidence, and reasoning.
        """
        signals = []
        reasoning = {}

        # Profitability analysis
        profitability_signal, profitability_reasoning = self._analyze_profitability(
            metrics
        )
        signals.append(profitability_signal)
        reasoning["profitability_signal"] = profitability_reasoning

        # Growth analysis
        growth_signal, growth_reasoning = self._analyze_growth(metrics)
        signals.append(growth_signal)
        reasoning["growth_signal"] = growth_reasoning

        # Financial health analysis
        health_signal, health_reasoning = self._analyze_financial_health(metrics)
        signals.append(health_signal)
        reasoning["financial_health_signal"] = health_reasoning

        # Valuation analysis
        valuation_signal, valuation_reasoning = self._analyze_valuation(metrics)
        signals.append(valuation_signal)
        reasoning["price_ratios_signal"] = valuation_reasoning

        # Aggregate all signals to get overall signal and confidence
        overall_signal, confidence = self._calculate_overall_signal(signals)

        return {
            "signal": overall_signal,
            "confidence": confidence,
            "reasoning": reasoning,
        }

    def _analyze_profitability(self, metrics: dict) -> tuple[str, dict]:
        """
        Analyze profitability using ROE, net margin, and operating margin.
        Returns a signal and details.
        """
        roe = metrics.get("return_on_equity")
        net_margin = metrics.get("net_margin")
        op_margin = metrics.get("operating_margin")

        score = 0
        score += 1 if roe and roe > 0.15 else 0
        score += 1 if net_margin and net_margin > 0.20 else 0
        score += 1 if op_margin and op_margin > 0.15 else 0

        # Signal logic: bullish (2+), neutral (1), bearish (0)
        signal = "bullish" if score >= 2 else "bearish" if score == 0 else "neutral"
        details = (
            (f"ROE: {roe:.2%}" if roe else "ROE: N/A")
            + ", "
            + (f"Net Margin: {net_margin:.2%}" if net_margin else "Net Margin: N/A")
            + ", "
            + (f"Op Margin: {op_margin:.2%}" if op_margin else "Op Margin: N/A")
        )

        return signal, {"signal": signal, "details": details}

    def _analyze_growth(self, metrics: dict) -> tuple[str, dict]:
        """
        Analyze growth using revenue, earnings, and book value growth.
        Returns a signal and details.
        """
        revenue_growth = metrics.get("revenue_growth")
        earnings_growth = metrics.get("earnings_growth")
        book_value_growth = metrics.get("book_value_growth")

        score = 0
        score += 1 if revenue_growth and revenue_growth > 0.10 else 0
        score += 1 if earnings_growth and earnings_growth > 0.10 else 0
        score += 1 if book_value_growth and book_value_growth > 0.10 else 0

        # Signal logic: bullish (2+), neutral (1), bearish (0)
        signal = "bullish" if score >= 2 else "bearish" if score == 0 else "neutral"
        details = (
            (
                f"Revenue Growth: {revenue_growth:.2%}"
                if revenue_growth
                else "Revenue Growth: N/A"
            )
            + ", "
            + (
                f"Earnings Growth: {earnings_growth:.2%}"
                if earnings_growth
                else "Earnings Growth: N/A"
            )
        )

        return signal, {"signal": signal, "details": details}

    def _analyze_financial_health(self, metrics: dict) -> tuple[str, dict]:
        """
        Analyze financial health using current ratio, debt/equity, and FCF per share.
        Returns a signal and details.
        """
        current_ratio = metrics.get("current_ratio")
        debt_to_equity = metrics.get("debt_to_equity")
        fcf_per_share = metrics.get("free_cash_flow_per_share")
        eps = metrics.get("earnings_per_share")

        score = 0
        score += 1 if current_ratio and current_ratio > 1.5 else 0
        score += 1 if debt_to_equity and debt_to_equity < 0.5 else 0
        score += 1 if (fcf_per_share and eps and fcf_per_share > eps * 0.8) else 0

        # Signal logic: bullish (2+), neutral (1), bearish (0)
        signal = "bullish" if score >= 2 else "bearish" if score == 0 else "neutral"
        details = (
            (
                f"Current Ratio: {current_ratio:.2f}"
                if current_ratio
                else "Current Ratio: N/A"
            )
            + ", "
            + (f"D/E: {debt_to_equity:.2f}" if debt_to_equity else "D/E: N/A")
        )

        return signal, {"signal": signal, "details": details}

    def _analyze_valuation(self, metrics: dict) -> tuple[str, dict]:
        """
        Analyze valuation using P/E, P/B, and P/S ratios.
        Returns a signal and details.
        """
        pe_ratio = metrics.get("price_to_earnings_ratio")
        pb_ratio = metrics.get("price_to_book_ratio")
        ps_ratio = metrics.get("price_to_sales_ratio")

        score = 0
        score += 1 if pe_ratio and pe_ratio > 25 else 0
        score += 1 if pb_ratio and pb_ratio > 3 else 0
        score += 1 if ps_ratio and ps_ratio > 5 else 0

        # Signal logic: bearish (2+), neutral (1), bullish (0)
        signal = "bearish" if score >= 2 else "bullish" if score == 0 else "neutral"
        details = (
            (f"P/E: {pe_ratio:.2f}" if pe_ratio else "P/E: N/A")
            + ", "
            + (f"P/B: {pb_ratio:.2f}" if pb_ratio else "P/B: N/A")
            + ", "
            + (f"P/S: {ps_ratio:.2f}" if ps_ratio else "P/S: N/A")
        )

        return signal, {"signal": signal, "details": details}

    def _calculate_overall_signal(self, signals: list[str]) -> tuple[str, int]:
        """
        Aggregate all individual signals to produce an overall signal and confidence score.
        """
        bullish_count = signals.count("bullish")
        bearish_count = signals.count("bearish")

        if bullish_count > bearish_count:
            overall_signal = "bullish"
            confidence = round((bullish_count / len(signals)) * 100)
        elif bearish_count > bullish_count:
            overall_signal = "bearish"
            confidence = round((bearish_count / len(signals)) * 100)
        else:
            overall_signal = "neutral"
            confidence = round((max(bullish_count, bearish_count) / len(signals)) * 100)

        return overall_signal, confidence
