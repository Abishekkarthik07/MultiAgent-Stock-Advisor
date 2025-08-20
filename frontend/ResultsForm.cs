using System;
using System.Collections.Generic;
using System.Windows.Forms;

namespace PortfolioSimulationApp
{
    public partial class ResultsForm : Form
    {
        public ResultsForm()
        {
            InitializeComponent();
        }

        // Accepts Dictionary<string, Dictionary<string, object>>
        public void SetResults(Dictionary<string, Dictionary<string, object>> results, string summary)
        {
            // Find all tickers present in any portfolio snapshot
            var tickers = new HashSet<string>();
            foreach (var kvp in results)
            {
                if (kvp.Value.TryGetValue("portfolio", out var portfolioObj) && portfolioObj is System.Text.Json.JsonElement portfolioElem)
                {
                    if (portfolioElem.TryGetProperty("positions", out var positionsElem) && positionsElem.ValueKind == System.Text.Json.JsonValueKind.Object)
                    {
                        foreach (var tickerProp in positionsElem.EnumerateObject())
                        {
                            tickers.Add(tickerProp.Name);
                        }
                    }
                }
                else if (kvp.Value.TryGetValue("portfolio", out var portfolioDict) && portfolioDict is Dictionary<string, object> dict)
                {
                    if (dict.TryGetValue("positions", out var positionsObj) && positionsObj is Dictionary<string, object> positionsDict)
                    {
                        foreach (var ticker in positionsDict.Keys)
                        {
                            tickers.Add(ticker);
                        }
                    }
                }
            }

            // Build columns: Date, PortfolioValue, Cash, MarginRequirement, MarginUsed, [Ticker_LongQty, Ticker_ShortQty, ...]
            var rows = new List<DetailedResultRow>();
            foreach (var kvp in results)
            {
                var date = kvp.Key;
                var dict = kvp.Value;
                double portfolioValue = dict.ContainsKey("portfolio_value") ? Convert.ToDouble(dict["portfolio_value"]) : 0;

                // Default values
                double cash = 0, marginRequirement = 0, marginUsed = 0;
                var tickerData = new Dictionary<string, TickerPosition>();

                // Try to extract portfolio details
                if (dict.TryGetValue("portfolio", out var portfolioObj))
                {
                    // If portfolioObj is a JsonElement (from deserialization)
                    if (portfolioObj is System.Text.Json.JsonElement portfolioElem)
                    {
                        if (portfolioElem.TryGetProperty("cash", out var cashElem)) cash = cashElem.GetDouble();
                        if (portfolioElem.TryGetProperty("margin_requirement", out var mrElem)) marginRequirement = mrElem.GetDouble();
                        if (portfolioElem.TryGetProperty("margin_used", out var muElem)) marginUsed = muElem.GetDouble();

                        if (portfolioElem.TryGetProperty("positions", out var positionsElem) && positionsElem.ValueKind == System.Text.Json.JsonValueKind.Object)
                        {
                            foreach (var tickerProp in positionsElem.EnumerateObject())
                            {
                                var posElem = tickerProp.Value;
                                tickerData[tickerProp.Name] = new TickerPosition
                                {
                                    LongQty = posElem.TryGetProperty("long", out var lq) ? lq.GetInt32() : 0,
                                    ShortQty = posElem.TryGetProperty("short", out var sq) ? sq.GetInt32() : 0,
                                    LongCostBasis = posElem.TryGetProperty("long_cost_basis", out var lcb) ? lcb.GetDouble() : 0,
                                    ShortCostBasis = posElem.TryGetProperty("short_cost_basis", out var scb) ? scb.GetDouble() : 0
                                };
                            }
                        }
                    }
                    // If portfolioObj is a Dictionary (shouldn't happen with your current pipeline, but safe fallback)
                    else if (portfolioObj is Dictionary<string, object> portfolioDict)
                    {
                        cash = Convert.ToDouble(portfolioDict.GetValueOrDefault("cash", 0));
                        marginRequirement = Convert.ToDouble(portfolioDict.GetValueOrDefault("margin_requirement", 0));
                        marginUsed = Convert.ToDouble(portfolioDict.GetValueOrDefault("margin_used", 0));
                        if (portfolioDict.TryGetValue("positions", out var positionsObj) && positionsObj is Dictionary<string, object> positionsDict)
                        {
                            foreach (var ticker in tickers)
                            {
                                if (positionsDict.TryGetValue(ticker, out var posObj) && posObj is Dictionary<string, object> posDict)
                                {
                                    tickerData[ticker] = new TickerPosition
                                    {
                                        LongQty = Convert.ToInt32(posDict.GetValueOrDefault("long", 0)),
                                        ShortQty = Convert.ToInt32(posDict.GetValueOrDefault("short", 0)),
                                        LongCostBasis = Convert.ToDouble(posDict.GetValueOrDefault("long_cost_basis", 0)),
                                        ShortCostBasis = Convert.ToDouble(posDict.GetValueOrDefault("short_cost_basis", 0))
                                    };
                                }
                            }
                        }
                    }
                }

                var row = new DetailedResultRow
                {
                    Date = date,
                    PortfolioValue = portfolioValue,
                    Cash = cash,
                    MarginRequirement = marginRequirement,
                    MarginUsed = marginUsed,
                    TickerPositions = new Dictionary<string, TickerPosition>()
                };

                // Fill ticker positions for all tickers (missing ones get zeroes)
                foreach (var ticker in tickers)
                {
                    if (tickerData.TryGetValue(ticker, out var pos))
                        row.TickerPositions[ticker] = pos;
                    else
                        row.TickerPositions[ticker] = new TickerPosition();
                }

                rows.Add(row);
            }

            // Build DataTable for grid
            var table = new System.Data.DataTable();
            table.Columns.Add("Date", typeof(string));
            table.Columns.Add("Portfolio Value", typeof(double));
            table.Columns.Add("Cash", typeof(double));
            table.Columns.Add("Margin Requirement", typeof(double));
            table.Columns.Add("Margin Used", typeof(double));
            foreach (var ticker in tickers)
            {
                table.Columns.Add($"{ticker} Long Qty", typeof(int));
                table.Columns.Add($"{ticker} Short Qty", typeof(int));
                table.Columns.Add($"{ticker} Long Cost Basis", typeof(double));
                table.Columns.Add($"{ticker} Short Cost Basis", typeof(double));
            }

            foreach (var row in rows)
            {
                var values = new List<object>
                {
                    row.Date ?? string.Empty,
                    row.PortfolioValue,
                    row.Cash,
                    row.MarginRequirement,
                    row.MarginUsed
                };
                foreach (var ticker in tickers)
                {
                    var pos = row.TickerPositions[ticker];
                    values.Add(pos.LongQty);
                    values.Add(pos.ShortQty);
                    values.Add(pos.LongCostBasis);
                    values.Add(pos.ShortCostBasis);
                }
                table.Rows.Add(values.ToArray());
            }

            dataGridView.DataSource = table;
            lblSummary.Text = summary;
        }

        // Helper classes
        public class DetailedResultRow
        {
            public string? Date { get; set; }
            public double PortfolioValue { get; set; }
            public double Cash { get; set; }
            public double MarginRequirement { get; set; }
            public double MarginUsed { get; set; }
            public Dictionary<string, TickerPosition> TickerPositions { get; set; } = new();
        }

        public class TickerPosition
        {
            public int LongQty { get; set; }
            public int ShortQty { get; set; }
            public double LongCostBasis { get; set; }
            public double ShortCostBasis { get; set; }
        }
    }
}