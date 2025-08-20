using System;
using System.Windows.Forms;
using System.IO;
using System.Text.Json;
using System.Diagnostics;
using System.Collections.Generic;
using System.Threading.Tasks;

namespace PortfolioSimulationApp
{
    public partial class MainForm : Form
    {
        public MainForm()
        {
            InitializeComponent();
        }

        private async void btnRunSimulation_Click(object sender, EventArgs e)
        {

            btnRunSimulation.Enabled = false;
            progressBar.Style = ProgressBarStyle.Marquee;
            progressBar.Visible = true;
            lblStatus.Text = "Simulation running... (this may take several minutes)";

            // 1. Collect portfolio data
            var portfolio = new
            {
                cash = nudCash.Value,
                margin_requirement = nudMarginRequirement.Value,
                margin_used = nudMarginUsed.Value,
                positions = new Dictionary<string, object>
                {
                    ["AAPL"] = new { long_qty = nudAAPLLong.Value, short_qty = nudAAPLShort.Value, long_cost_basis = nudAAPLLongCost.Value, short_cost_basis = nudAAPLShortCost.Value },
                    ["MSFT"] = new { long_qty = nudMSFTLong.Value, short_qty = nudMSFTShort.Value, long_cost_basis = nudMSFTLongCost.Value, short_cost_basis = nudMSFTShortCost.Value },
                    ["TSLA"] = new { long_qty = nudTSLALong.Value, short_qty = nudTSLAShort.Value, long_cost_basis = nudTSLALongCost.Value, short_cost_basis = nudTSLAShortCost.Value },
                    ["NVDA"] = new { long_qty = nudNVDALong.Value, short_qty = nudNVDAShort.Value, long_cost_basis = nudNVDALongCost.Value, short_cost_basis = nudNVDAShortCost.Value }
                }
            };

            // 2. Write to ../src/data/portfolio-test.json
            var jsonPath = Path.GetFullPath(Path.Combine(Application.StartupPath, @"..\..\..\..\src\data\portfolio-test.json"));
            var dirName = Path.GetDirectoryName(jsonPath);
            if (dirName != null)
            {
                Directory.CreateDirectory(dirName);
            }
            File.WriteAllText(jsonPath, JsonSerializer.Serialize(portfolio, new JsonSerializerOptions { WriteIndented = true }));

            // 3. Collect simulation parameters
            var tickers = new List<string>();
            if (chkAAPL.Checked) tickers.Add("AAPL");
            if (chkMSFT.Checked) tickers.Add("MSFT");
            if (chkTSLA.Checked) tickers.Add("TSLA");
            if (chkNVDA.Checked) tickers.Add("NVDA");

            var startDate = dtpStartDate.Value.ToString("yyyy-MM-dd");
            var endDate = dtpEndDate.Value.ToString("yyyy-MM-dd");
            var interval = (int)nudInterval.Value;

            // 4. Build Python command
            var scriptPath = Path.GetFullPath(
                Path.Combine(Application.StartupPath, @"..\..\..\..\src\simulation-fe.py")
            );
            var args = $"\"{scriptPath}\" --start_date {startDate} --end_date {endDate} --tickers {string.Join(" ", tickers)} --interval {interval} --portfolio_path {jsonPath}";
            // 5. Run Python script
            var psi = new ProcessStartInfo
            {
                FileName = "python",
                Arguments = args,
                WorkingDirectory = Path.GetFullPath(Path.Combine(Application.StartupPath, @"..")),
                RedirectStandardOutput = true,
                RedirectStandardError = true,
                UseShellExecute = false,
                CreateNoWindow = true
            };

            string output;
            using (var process = new Process())
            {
                process.StartInfo = psi;
                process.Start();


                //string stdOut = await process.StandardOutput.ReadToEndAsync();
                string stdErr = await process.StandardError.ReadToEndAsync();

                output = await process.StandardOutput.ReadToEndAsync();
                await process.WaitForExitAsync();

                if (!string.IsNullOrEmpty(stdErr))
                {
                    MessageBox.Show("Python error:\n" + stdErr, "Python Error", MessageBoxButtons.OK, MessageBoxIcon.Error);
                    return;
                }
            }


            progressBar.Visible = false;
            btnRunSimulation.Enabled = true;
            lblStatus.Text = "Simulation complete.";

            if (string.IsNullOrWhiteSpace(output))
            {
                MessageBox.Show("Simulation script did not return any data. Please check the Python script.", "Error", MessageBoxButtons.OK, MessageBoxIcon.Error);
                return;
            }

            // 6. Parse JSON output (handle JsonElement properly)
            var resultsDict = new Dictionary<string, Dictionary<string, object>>();
            try
            {
                var root = JsonSerializer.Deserialize<Dictionary<string, System.Text.Json.JsonElement>>(output);
                if (root != null)
                {
                    foreach (var kv in root)
                    {
                        var date = kv.Key;
                        var element = kv.Value;

                        double portfolioValue = 0.0;
                        if (element.TryGetProperty("portfolio_value", out var pvElem))
                        {
                            if (pvElem.ValueKind == System.Text.Json.JsonValueKind.Number)
                            {
                                portfolioValue = pvElem.GetDouble();
                            }
                            else if (pvElem.ValueKind == System.Text.Json.JsonValueKind.String)
                            {
                                double.TryParse(pvElem.GetString(), out portfolioValue);
                            }
                        }

                        var inner = new Dictionary<string, object>
                        {
                            ["portfolio_value"] = portfolioValue
                        };

                        // Optionally include portfolio as JSON string so callers can inspect it
                        if (element.TryGetProperty("portfolio", out var portfolioElem))
                        {
                            inner["portfolio"] = portfolioElem.ToString();
                        }
                        else
                        {
                            inner["portfolio"] = null!;
                        }

                        resultsDict[date] = inner;
                    }
                }
            }
            catch (Exception ex)
            {
                MessageBox.Show("Failed to parse simulation output: " + ex.Message, "Error", MessageBoxButtons.OK, MessageBoxIcon.Error);
                resultsDict = new Dictionary<string, Dictionary<string, object>>();
            }

            string summary = "Simulation complete."; // You can build a summary from results if needed

            // 7. Show ResultsForm
            var resultsForm = new ResultsForm();
            resultsForm.SetResults(resultsDict, summary);
            resultsForm.ShowDialog();
        }
    }
}