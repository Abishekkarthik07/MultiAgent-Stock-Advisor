# AI-Powered Financial Portfolio Manager

## Overview

This project is an **AI-powered financial portfolio manager** that leverages a **multi-agent architecture** to analyze stocks and make investment decisions. It combines the wisdom of legendary investors—Warren Buffett, Charlie Munger, Peter Lynch, and Ben Graham—through dedicated AI agents, alongside traditional quantitative models and risk management. The system is designed for extensibility, transparency, and robust decision-making, suitable for both research and practical portfolio management.

---

## Features

- **Multi-Agent Decision System:**

  - **4 AI Agents:** Each emulates the investment philosophy and analysis style of a legendary investor.
    - **Warren Buffett Agent:** Focuses on economic moats, management quality, financial strength, and intrinsic value.
    - **Charlie Munger Agent:** Emphasizes mental models, moat strength, management integrity, predictability, and valuation.
    - **Peter Lynch Agent:** Prioritizes growth at a reasonable price (GARP), PEG ratio, and "invest in what you know".
    - **Ben Graham Agent:** Applies classic value investing, margin of safety, net-net, and financial strength checks.
  - **4 Non-AI Agents:**
    - **Fundamentals Agent:** Analyzes financial health, profitability, and cash flow using standard ratios.
    - **Valuation Agent:** Runs DCF, owner earnings, EV/EBITDA, and residual income models.
    - **Technicals Agent:** Assesses price trends, momentum, volatility, and statistical arbitrage.
    - **Sentiment Agent:** Evaluates news sentiment and market mood.
  - **Risk Manager:** Calculates position limits and risk exposure for each ticker.
  - **Portfolio Manager:** Aggregates all agent outputs and makes final trading decisions.

- **Extensive Data Integration:**

  - Pulls financial metrics, line items, insider trades, and news for each ticker.
  - Uses both annual and trailing-twelve-month (TTM) data for robust analysis.

- **Transparent Reasoning:**

  - Each agent provides detailed, human-readable reasoning for its output.
  - Outputs include signal (bullish, bearish, neutral), confidence score, and supporting analysis.

- **Modular & Extensible:**
  - Easy to add new agents or modify existing ones.
  - Clean separation between AI and non-AI logic.

---

## Project Structure

```
.env
.gitignore
README.md
references.txt
requirements.txt
simulation-cash-only.PNG
simulation.PNG
src/
    main.py
    simulation.py
    test_each_agent.py
    agents/
        portfolio_manager.py
        risk_manager.py
        agents/
            portfolio_manager.py
            risk_manager.py
            ai_agents/
                warren_buffett.py
                charlie_munger.py
                peter_lynch.py
                ben_graham.py
            non_ai_agents/
                fundamentals.py
                sentiment.py
                valuation.py
                technicals.py
        data/
            cache.py
            explained-portfolio.md
            models.py
            portfolio.json
        logs/
            portfolio_manager_*.log
    tools/
        __init__.py
        api.py
        llm.py
        nlp.py
test/
```

---

## How It Works

### 1. Data Acquisition

- **Financial Data:**
  - Uses APIs (see [`tools/api.py`](src/tools/api.py)) to fetch financial metrics, line items, insider trades, and news for each ticker.

### 2. Agent Analysis

- **AI Agents:**

  - Each agent (e.g., [`WarrenBuffettAgent`](src/agents/ai_agents/warren_buffett.py)) analyzes stocks using its namesake's principles.
  - Outputs a signal, confidence, and detailed reasoning.
  - Uses LLMs (see [`tools/llm.py`](src/tools/llm.py)) for natural language reasoning and synthesis.

- **Non-AI Agents:**

  - Use deterministic calculations (ratios, models) to output signals and reasoning.

- **Risk Manager:**
  - Assesses position limits and risk exposure for each ticker.

### 3. Portfolio Management

- **PortfolioManager:**
  - Aggregates all agent outputs.
  - Uses a prompt-based LLM (see [`call_deepseek_portfolio`](src/tools/llm.py)) to synthesize a final trading decision.
  - Decisions include buy/sell/hold signals, position sizing, and rationale.

### 4. Logging & Output

- All decisions and reasoning are logged to [`logs/`](src/logs/).
- Results can be printed or exported for further analysis.

---

## Usage

### Installation

1. **Clone the repository:**

   ```sh
   git clone https://github.com/yourusername/ai-portfolio-manager.git
   cd ai-portfolio-manager
   ```

2. **Install dependencies:**

   ```sh
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**  
   Edit `.env` as needed for API keys and settings.

### Running Analysis

- **Run all agents on a set of tickers:**

  ```sh
  python src/test_each_agent.py
  ```

  - Edit `src/test_each_agent.py` to select which agent(s) to run and which tickers to analyze.

- **Run full portfolio manager:**
  ```sh
  python src/main.py
  ```
  - This will aggregate all agent outputs and make portfolio decisions.

### Simulations

- Use `src/simulation.py` for running portfolio simulations.
- See `simulation.PNG` and `simulation-cash-only.PNG` for example outputs.

---

## Agent Details

### AI Agents

- **WarrenBuffettAgent:**

  - [src/agents/ai_agents/warren_buffett.py](src/agents/ai_agents/warren_buffett.py)
  - Evaluates circle of competence, moat, management, financial strength, intrinsic value, and margin of safety.

- **CharlieMungerAgent:**

  - [src/agents/ai_agents/charlie_munger.py](src/agents/ai_agents/charlie_munger.py)
  - Focuses on mental models, moat strength, management quality, predictability, and valuation.

- **PeterLynchAgent:**

  - [src/agents/ai_agents/peter_lynch.py](src/agents/ai_agents/peter_lynch.py)
  - Emphasizes GARP, PEG ratio, growth, and qualitative business understanding.

- **BenGrahamAgent:**
  - [src/agents/ai_agents/ben_graham.py](src/agents/ai_agents/ben_graham.py)
  - Applies net-net, Graham Number, financial strength, and earnings stability.

### Non-AI Agents

- **FundamentalsAgent:**

  - [src/agents/non_ai_agents/fundamentals.py](src/agents/non_ai_agents/fundamentals.py)
  - Analyzes current ratio, debt/equity, FCF per share, ROE, margins.

- **ValuationAgent:**

  - [src/agents/non_ai_agents/valuation.py](src/agents/non_ai_agents/valuation.py)
  - Runs DCF, owner earnings, EV/EBITDA, residual income models.

- **TechnicalsAgent:**

  - [src/agents/non_ai_agents/technicals.py](src/agents/non_ai_agents/technicals.py)
  - Assesses price trends, momentum, volatility, and statistical arbitrage.

- **SentimentAgent:**

  - [src/agents/non_ai_agents/sentiment.py](src/agents/non_ai_agents/sentiment.py)
  - Evaluates news sentiment and market mood.

### RiskManagementAgent

- [src/agents/risk_manager.py](src/agents/risk_manager.py)
- Calculates position limits and risk exposure.

### PortfolioManager

- [src/agents/portfolio_manager.py](src/agents/portfolio_manager.py)
- Aggregates all agent outputs and makes final trading decisions.

---

## References

The logic and methodology are grounded in the investment philosophies of the agents, with supporting articles and papers listed in [`references.txt`](references.txt).  
See [`src/data/explained-portfolio.md`](src/data/explained-portfolio.md) for explanations of fields stored in portfolio.json and their concepts.

---

## Extending the Project

- **Add new agents:**

  - Create a new agent class in `src/agents/ai_agents/` or `src/agents/non_ai_agents/`.
  - Register it in `PortfolioManager` ([src/agents/portfolio_manager.py](src/agents/portfolio_manager.py)).

- **Modify agent logic:**

  - Each agent's analysis functions are modular and documented.

- **Change data sources:**
  - Update [`tools/api.py`](src/tools/api.py) for new APIs or data providers.

---

## License

This project is for educational and research purposes.

---

## Acknowledgements

- Inspired by [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund).
- Inspired by the investment philosophies of Warren Buffett, Charlie Munger, Peter Lynch, and Ben Graham.
- Uses [LangChain](https://github.com/langchain-ai/langchain) for LLM integration.
- See [`references.txt`](references.txt) for full bibliography.

---
