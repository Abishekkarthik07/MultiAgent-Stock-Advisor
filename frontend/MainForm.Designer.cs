namespace PortfolioSimulationApp
{
    partial class MainForm
    {
        private System.ComponentModel.IContainer components = null;
        private System.Windows.Forms.GroupBox grpPortfolio;
        private System.Windows.Forms.Label lblCash;
        private System.Windows.Forms.NumericUpDown nudCash;
        private System.Windows.Forms.Label lblMarginRequirement;
        private System.Windows.Forms.NumericUpDown nudMarginRequirement;
        private System.Windows.Forms.Label lblMarginUsed;
        private System.Windows.Forms.NumericUpDown nudMarginUsed;

        // Position controls
        private System.Windows.Forms.GroupBox grpPositions;
        private System.Windows.Forms.Label lblAAPL;
        private System.Windows.Forms.NumericUpDown nudAAPLLong;
        private System.Windows.Forms.NumericUpDown nudAAPLShort;
        private System.Windows.Forms.NumericUpDown nudAAPLLongCost;
        private System.Windows.Forms.NumericUpDown nudAAPLShortCost;

        private System.Windows.Forms.Label lblMSFT;
        private System.Windows.Forms.NumericUpDown nudMSFTLong;
        private System.Windows.Forms.NumericUpDown nudMSFTShort;
        private System.Windows.Forms.NumericUpDown nudMSFTLongCost;
        private System.Windows.Forms.NumericUpDown nudMSFTShortCost;

        private System.Windows.Forms.Label lblTSLA;
        private System.Windows.Forms.NumericUpDown nudTSLALong;
        private System.Windows.Forms.NumericUpDown nudTSLAShort;
        private System.Windows.Forms.NumericUpDown nudTSLALongCost;
        private System.Windows.Forms.NumericUpDown nudTSLAShortCost;

        private System.Windows.Forms.Label lblNVDA;
        private System.Windows.Forms.NumericUpDown nudNVDALong;
        private System.Windows.Forms.NumericUpDown nudNVDAShort;
        private System.Windows.Forms.NumericUpDown nudNVDALongCost;
        private System.Windows.Forms.NumericUpDown nudNVDAShortCost;

        // Simulation controls
        private System.Windows.Forms.GroupBox grpSimulation;
        private System.Windows.Forms.Label lblStartDate;
        private System.Windows.Forms.DateTimePicker dtpStartDate;
        private System.Windows.Forms.Label lblEndDate;
        private System.Windows.Forms.DateTimePicker dtpEndDate;
        private System.Windows.Forms.Label lblInterval;
        private System.Windows.Forms.NumericUpDown nudInterval;

        // Ticker selection
        private System.Windows.Forms.GroupBox grpTickers;
        private System.Windows.Forms.CheckBox chkAAPL;
        private System.Windows.Forms.CheckBox chkMSFT;
        private System.Windows.Forms.CheckBox chkTSLA;
        private System.Windows.Forms.CheckBox chkNVDA;

        // Action controls
        private System.Windows.Forms.Button btnRunSimulation;
        private System.Windows.Forms.ProgressBar progressBar;
        private System.Windows.Forms.Label lblStatus;

        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        private void InitializeComponent()
        {
            this.grpPortfolio = new System.Windows.Forms.GroupBox();
            this.lblCash = new System.Windows.Forms.Label();
            this.nudCash = new System.Windows.Forms.NumericUpDown();
            this.lblMarginRequirement = new System.Windows.Forms.Label();
            this.nudMarginRequirement = new System.Windows.Forms.NumericUpDown();
            this.lblMarginUsed = new System.Windows.Forms.Label();
            this.nudMarginUsed = new System.Windows.Forms.NumericUpDown();

            this.grpPositions = new System.Windows.Forms.GroupBox();
            this.lblAAPL = new System.Windows.Forms.Label();
            this.nudAAPLLong = new System.Windows.Forms.NumericUpDown();
            this.nudAAPLShort = new System.Windows.Forms.NumericUpDown();
            this.nudAAPLLongCost = new System.Windows.Forms.NumericUpDown();
            this.nudAAPLShortCost = new System.Windows.Forms.NumericUpDown();

            this.lblMSFT = new System.Windows.Forms.Label();
            this.nudMSFTLong = new System.Windows.Forms.NumericUpDown();
            this.nudMSFTShort = new System.Windows.Forms.NumericUpDown();
            this.nudMSFTLongCost = new System.Windows.Forms.NumericUpDown();
            this.nudMSFTShortCost = new System.Windows.Forms.NumericUpDown();

            this.lblTSLA = new System.Windows.Forms.Label();
            this.nudTSLALong = new System.Windows.Forms.NumericUpDown();
            this.nudTSLAShort = new System.Windows.Forms.NumericUpDown();
            this.nudTSLALongCost = new System.Windows.Forms.NumericUpDown();
            this.nudTSLAShortCost = new System.Windows.Forms.NumericUpDown();

            this.lblNVDA = new System.Windows.Forms.Label();
            this.nudNVDALong = new System.Windows.Forms.NumericUpDown();
            this.nudNVDAShort = new System.Windows.Forms.NumericUpDown();
            this.nudNVDALongCost = new System.Windows.Forms.NumericUpDown();
            this.nudNVDAShortCost = new System.Windows.Forms.NumericUpDown();

            this.grpSimulation = new System.Windows.Forms.GroupBox();
            this.lblStartDate = new System.Windows.Forms.Label();
            this.dtpStartDate = new System.Windows.Forms.DateTimePicker();
            this.lblEndDate = new System.Windows.Forms.Label();
            this.dtpEndDate = new System.Windows.Forms.DateTimePicker();
            this.lblInterval = new System.Windows.Forms.Label();
            this.nudInterval = new System.Windows.Forms.NumericUpDown();

            this.grpTickers = new System.Windows.Forms.GroupBox();
            this.chkAAPL = new System.Windows.Forms.CheckBox();
            this.chkMSFT = new System.Windows.Forms.CheckBox();
            this.chkTSLA = new System.Windows.Forms.CheckBox();
            this.chkNVDA = new System.Windows.Forms.CheckBox();

            this.btnRunSimulation = new System.Windows.Forms.Button();
            this.progressBar = new System.Windows.Forms.ProgressBar();
            this.lblStatus = new System.Windows.Forms.Label();

            ((System.ComponentModel.ISupportInitialize)(this.nudCash)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.nudMarginRequirement)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.nudMarginUsed)).BeginInit();
            // ... other BeginInit calls
            this.grpPortfolio.SuspendLayout();
            this.grpPositions.SuspendLayout();
            this.grpSimulation.SuspendLayout();
            this.grpTickers.SuspendLayout();
            this.SuspendLayout();

            // 
            // grpPortfolio
            // 
            this.grpPortfolio.Controls.Add(this.lblCash);
            this.grpPortfolio.Controls.Add(this.nudCash);
            this.grpPortfolio.Controls.Add(this.lblMarginRequirement);
            this.grpPortfolio.Controls.Add(this.nudMarginRequirement);
            this.grpPortfolio.Controls.Add(this.lblMarginUsed);
            this.grpPortfolio.Controls.Add(this.nudMarginUsed);
            this.grpPortfolio.Location = new System.Drawing.Point(12, 12);
            this.grpPortfolio.Name = "grpPortfolio";
            this.grpPortfolio.Size = new System.Drawing.Size(380, 120);
            this.grpPortfolio.TabIndex = 0;
            this.grpPortfolio.TabStop = false;
            this.grpPortfolio.Text = "Portfolio Settings";

            // 
            // lblCash
            // 
            this.lblCash.AutoSize = true;
            this.lblCash.Location = new System.Drawing.Point(15, 25);
            this.lblCash.Name = "lblCash";
            this.lblCash.Size = new System.Drawing.Size(34, 13);
            this.lblCash.TabIndex = 0;
            this.lblCash.Text = "Cash:";

            // 
            // nudCash
            // 
            this.nudCash.DecimalPlaces = 2;
            this.nudCash.Location = new System.Drawing.Point(150, 23);
            this.nudCash.Maximum = new decimal(new int[] { 1000000000, 0, 0, 0 });
            this.nudCash.Name = "nudCash";
            this.nudCash.Size = new System.Drawing.Size(120, 20);
            this.nudCash.TabIndex = 1;
            this.nudCash.Value = new decimal(new int[] { 1000000, 0, 0, 0 });

            // 
            // lblMarginRequirement
            // 
            this.lblMarginRequirement.AutoSize = true;
            this.lblMarginRequirement.Location = new System.Drawing.Point(15, 52);
            this.lblMarginRequirement.Name = "lblMarginRequirement";
            this.lblMarginRequirement.Size = new System.Drawing.Size(100, 13);
            this.lblMarginRequirement.TabIndex = 2;
            this.lblMarginRequirement.Text = "Margin Requirement:";

            // 
            // nudMarginRequirement
            // 
            this.nudMarginRequirement.DecimalPlaces = 2;
            this.nudMarginRequirement.Increment = new decimal(new int[] { 1, 0, 0, 131072 });
            this.nudMarginRequirement.Location = new System.Drawing.Point(150, 50);
            this.nudMarginRequirement.Maximum = new decimal(new int[] { 10, 0, 0, 0 });
            this.nudMarginRequirement.Name = "nudMarginRequirement";
            this.nudMarginRequirement.Size = new System.Drawing.Size(120, 20);
            this.nudMarginRequirement.TabIndex = 3;
            this.nudMarginRequirement.Value = new decimal(new int[] { 5, 0, 0, 65536 });

            // 
            // lblMarginUsed
            // 
            this.lblMarginUsed.AutoSize = true;
            this.lblMarginUsed.Location = new System.Drawing.Point(15, 79);
            this.lblMarginUsed.Name = "lblMarginUsed";
            this.lblMarginUsed.Size = new System.Drawing.Size(70, 13);
            this.lblMarginUsed.TabIndex = 4;
            this.lblMarginUsed.Text = "Margin Used:";

            // 
            // nudMarginUsed
            // 
            this.nudMarginUsed.DecimalPlaces = 2;
            this.nudMarginUsed.Location = new System.Drawing.Point(150, 77);
            this.nudMarginUsed.Maximum = new decimal(new int[] { 1000000000, 0, 0, 0 });
            this.nudMarginUsed.Name = "nudMarginUsed";
            this.nudMarginUsed.Size = new System.Drawing.Size(120, 20);
            this.nudMarginUsed.TabIndex = 5;

            // 
            // grpPositions
            // 
            this.grpPositions.Location = new System.Drawing.Point(12, 140);
            this.grpPositions.Name = "grpPositions";
            this.grpPositions.Size = new System.Drawing.Size(780, 200);
            this.grpPositions.TabIndex = 1;
            this.grpPositions.TabStop = false;
            this.grpPositions.Text = "Positions";

            // Add position controls (abbreviated for space)
            this.SetupPositionControls();

            // 
            // grpSimulation
            // 
            this.grpSimulation.Controls.Add(this.lblStartDate);
            this.grpSimulation.Controls.Add(this.dtpStartDate);
            this.grpSimulation.Controls.Add(this.lblEndDate);
            this.grpSimulation.Controls.Add(this.dtpEndDate);
            this.grpSimulation.Controls.Add(this.lblInterval);
            this.grpSimulation.Controls.Add(this.nudInterval);
            this.grpSimulation.Location = new System.Drawing.Point(410, 12);
            this.grpSimulation.Name = "grpSimulation";
            this.grpSimulation.Size = new System.Drawing.Size(380, 120);
            this.grpSimulation.TabIndex = 2;
            this.grpSimulation.TabStop = false;
            this.grpSimulation.Text = "Simulation Parameters";

            // 
            // lblStartDate
            // 
            this.lblStartDate.AutoSize = true;
            this.lblStartDate.Location = new System.Drawing.Point(15, 25);
            this.lblStartDate.Name = "lblStartDate";
            this.lblStartDate.Size = new System.Drawing.Size(58, 13);
            this.lblStartDate.TabIndex = 0;
            this.lblStartDate.Text = "Start Date:";

            // 
            // dtpStartDate
            // 
            this.dtpStartDate.Format = System.Windows.Forms.DateTimePickerFormat.Short;
            this.dtpStartDate.Location = new System.Drawing.Point(120, 23);
            this.dtpStartDate.Name = "dtpStartDate";
            this.dtpStartDate.Size = new System.Drawing.Size(120, 20);
            this.dtpStartDate.TabIndex = 1;

            // 
            // lblEndDate
            // 
            this.lblEndDate.AutoSize = true;
            this.lblEndDate.Location = new System.Drawing.Point(15, 52);
            this.lblEndDate.Name = "lblEndDate";
            this.lblEndDate.Size = new System.Drawing.Size(55, 13);
            this.lblEndDate.TabIndex = 2;
            this.lblEndDate.Text = "End Date:";

            // 
            // dtpEndDate
            // 
            this.dtpEndDate.Format = System.Windows.Forms.DateTimePickerFormat.Short;
            this.dtpEndDate.Location = new System.Drawing.Point(120, 50);
            this.dtpEndDate.Name = "dtpEndDate";
            this.dtpEndDate.Size = new System.Drawing.Size(120, 20);
            this.dtpEndDate.TabIndex = 3;

            // 
            // lblInterval
            // 
            this.lblInterval.AutoSize = true;
            this.lblInterval.Location = new System.Drawing.Point(15, 79);
            this.lblInterval.Name = "lblInterval";
            this.lblInterval.Size = new System.Drawing.Size(79, 13);
            this.lblInterval.TabIndex = 4;
            this.lblInterval.Text = "Interval (in days):";

            // 
            // nudInterval
            // 
            this.nudInterval.Location = new System.Drawing.Point(120, 77);
            this.nudInterval.Maximum = new decimal(new int[] { 365, 0, 0, 0 });
            this.nudInterval.Minimum = new decimal(new int[] { 1, 0, 0, 0 });
            this.nudInterval.Name = "nudInterval";
            this.nudInterval.Size = new System.Drawing.Size(120, 20);
            this.nudInterval.TabIndex = 5;
            this.nudInterval.Value = new decimal(new int[] { 7, 0, 0, 0 });

            // 
            // grpTickers
            // 
            this.grpTickers.Controls.Add(this.chkAAPL);
            this.grpTickers.Controls.Add(this.chkMSFT);
            this.grpTickers.Controls.Add(this.chkTSLA);
            this.grpTickers.Controls.Add(this.chkNVDA);
            this.grpTickers.Location = new System.Drawing.Point(12, 350);
            this.grpTickers.Name = "grpTickers";
            this.grpTickers.Size = new System.Drawing.Size(380, 80);
            this.grpTickers.TabIndex = 3;
            this.grpTickers.TabStop = false;
            this.grpTickers.Text = "Select Tickers";

            // 
            // chkAAPL
            // 
            this.chkAAPL.AutoSize = true;
            this.chkAAPL.Location = new System.Drawing.Point(20, 25);
            this.chkAAPL.Name = "chkAAPL";
            this.chkAAPL.Size = new System.Drawing.Size(52, 17);
            this.chkAAPL.TabIndex = 0;
            this.chkAAPL.Text = "AAPL";
            this.chkAAPL.UseVisualStyleBackColor = true;

            // 
            // chkMSFT
            // 
            this.chkMSFT.AutoSize = true;
            this.chkMSFT.Location = new System.Drawing.Point(90, 25);
            this.chkMSFT.Name = "chkMSFT";
            this.chkMSFT.Size = new System.Drawing.Size(54, 17);
            this.chkMSFT.TabIndex = 1;
            this.chkMSFT.Text = "MSFT";
            this.chkMSFT.UseVisualStyleBackColor = true;

            // 
            // chkTSLA
            // 
            this.chkTSLA.AutoSize = true;
            this.chkTSLA.Location = new System.Drawing.Point(20, 50);
            this.chkTSLA.Name = "chkTSLA";
            this.chkTSLA.Size = new System.Drawing.Size(54, 17);
            this.chkTSLA.TabIndex = 2;
            this.chkTSLA.Text = "TSLA";
            this.chkTSLA.UseVisualStyleBackColor = true;

            // 
            // chkNVDA
            // 
            this.chkNVDA.AutoSize = true;
            this.chkNVDA.Location = new System.Drawing.Point(90, 50);
            this.chkNVDA.Name = "chkNVDA";
            this.chkNVDA.Size = new System.Drawing.Size(56, 17);
            this.chkNVDA.TabIndex = 3;
            this.chkNVDA.Text = "NVDA";
            this.chkNVDA.UseVisualStyleBackColor = true;

            // 
            // btnRunSimulation
            // 
            this.btnRunSimulation.BackColor = System.Drawing.Color.FromArgb(((int)(((byte)(0)))), ((int)(((byte)(122)))), ((int)(((byte)(204)))));
            this.btnRunSimulation.FlatStyle = System.Windows.Forms.FlatStyle.Flat;
            this.btnRunSimulation.Font = new System.Drawing.Font("Microsoft Sans Serif", 12F, System.Drawing.FontStyle.Bold);
            this.btnRunSimulation.ForeColor = System.Drawing.Color.White;
            this.btnRunSimulation.Location = new System.Drawing.Point(410, 350);
            this.btnRunSimulation.Name = "btnRunSimulation";
            this.btnRunSimulation.Size = new System.Drawing.Size(200, 50);
            this.btnRunSimulation.TabIndex = 4;
            this.btnRunSimulation.Text = "Run Simulation";
            this.btnRunSimulation.UseVisualStyleBackColor = false;
            this.btnRunSimulation.Click += new System.EventHandler(this.btnRunSimulation_Click);

            // 
            // progressBar
            // 
            this.progressBar.Location = new System.Drawing.Point(410, 410);
            this.progressBar.Name = "progressBar";
            this.progressBar.Size = new System.Drawing.Size(380, 23);
            this.progressBar.TabIndex = 5;
            this.progressBar.Visible = false;

            // 
            // lblStatus
            // 
            this.lblStatus.AutoSize = true;
            this.lblStatus.Font = new System.Drawing.Font("Microsoft Sans Serif", 9F);
            this.lblStatus.Location = new System.Drawing.Point(410, 440);
            this.lblStatus.Name = "lblStatus";
            this.lblStatus.Size = new System.Drawing.Size(0, 15);
            this.lblStatus.TabIndex = 6;
            this.lblStatus.Visible = false;

            // 
            // MainForm
            // 
            this.AutoScaleDimensions = new System.Drawing.SizeF(6F, 13F);
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.ClientSize = new System.Drawing.Size(810, 470);
            this.Controls.Add(this.lblStatus);
            this.Controls.Add(this.progressBar);
            this.Controls.Add(this.btnRunSimulation);
            this.Controls.Add(this.grpTickers);
            this.Controls.Add(this.grpSimulation);
            this.Controls.Add(this.grpPositions);
            this.Controls.Add(this.grpPortfolio);
            this.FormBorderStyle = System.Windows.Forms.FormBorderStyle.FixedSingle;
            this.MaximizeBox = false;
            this.Name = "MainForm";
            this.StartPosition = System.Windows.Forms.FormStartPosition.CenterScreen;
            this.Text = "Financial Portfolio Manager - Simulator";

            ((System.ComponentModel.ISupportInitialize)(this.nudCash)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.nudMarginRequirement)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.nudMarginUsed)).EndInit();
            this.grpPortfolio.ResumeLayout(false);
            this.grpPortfolio.PerformLayout();
            this.grpPositions.ResumeLayout(false);
            this.grpPositions.PerformLayout();
            this.grpSimulation.ResumeLayout(false);
            this.grpSimulation.PerformLayout();
            this.grpTickers.ResumeLayout(false);
            this.grpTickers.PerformLayout();
            this.ResumeLayout(false);
            this.PerformLayout();
        }

        private void SetupPositionControls()
        {
            // Headers
            var lblTicker = new System.Windows.Forms.Label();
            lblTicker.Text = "Ticker";
            lblTicker.Location = new System.Drawing.Point(20, 20);
            lblTicker.Size = new System.Drawing.Size(50, 13);
            lblTicker.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold);
            this.grpPositions.Controls.Add(lblTicker);

            var lblLong = new System.Windows.Forms.Label();
            lblLong.Text = "Long Qty";
            lblLong.Location = new System.Drawing.Point(100, 20);
            lblLong.Size = new System.Drawing.Size(60, 13);
            lblLong.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold);
            this.grpPositions.Controls.Add(lblLong);

            var lblShort = new System.Windows.Forms.Label();
            lblShort.Text = "Short Qty";
            lblShort.Location = new System.Drawing.Point(180, 20);
            lblShort.Size = new System.Drawing.Size(60, 13);
            lblShort.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold);
            this.grpPositions.Controls.Add(lblShort);

            var lblLongCost = new System.Windows.Forms.Label();
            lblLongCost.Text = "Long Cost";
            lblLongCost.Location = new System.Drawing.Point(260, 20);
            lblLongCost.Size = new System.Drawing.Size(70, 13);
            lblLongCost.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold);
            this.grpPositions.Controls.Add(lblLongCost);

            var lblShortCost = new System.Windows.Forms.Label();
            lblShortCost.Text = "Short Cost";
            lblShortCost.Location = new System.Drawing.Point(350, 20);
            lblShortCost.Size = new System.Drawing.Size(70, 13);
            lblShortCost.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold);
            this.grpPositions.Controls.Add(lblShortCost);

            // AAPL row
            this.lblAAPL = new System.Windows.Forms.Label();
            this.lblAAPL.Text = "AAPL";
            this.lblAAPL.Location = new System.Drawing.Point(20, 45);
            this.lblAAPL.Size = new System.Drawing.Size(40, 13);
            this.grpPositions.Controls.Add(this.lblAAPL);

            this.nudAAPLLong = new System.Windows.Forms.NumericUpDown();
            this.nudAAPLLong.Location = new System.Drawing.Point(100, 43);
            this.nudAAPLLong.Size = new System.Drawing.Size(60, 20);
            this.nudAAPLLong.Maximum = 999999;
            this.grpPositions.Controls.Add(this.nudAAPLLong);

            this.nudAAPLShort = new System.Windows.Forms.NumericUpDown();
            this.nudAAPLShort.Location = new System.Drawing.Point(180, 43);
            this.nudAAPLShort.Size = new System.Drawing.Size(60, 20);
            this.nudAAPLShort.Maximum = 999999;
            this.grpPositions.Controls.Add(this.nudAAPLShort);

            this.nudAAPLLongCost = new System.Windows.Forms.NumericUpDown();
            this.nudAAPLLongCost.Location = new System.Drawing.Point(260, 43);
            this.nudAAPLLongCost.Size = new System.Drawing.Size(80, 20);
            this.nudAAPLLongCost.DecimalPlaces = 2;
            this.nudAAPLLongCost.Maximum = 999999;
            this.grpPositions.Controls.Add(this.nudAAPLLongCost);

            this.nudAAPLShortCost = new System.Windows.Forms.NumericUpDown();
            this.nudAAPLShortCost.Location = new System.Drawing.Point(350, 43);
            this.nudAAPLShortCost.Size = new System.Drawing.Size(80, 20);
            this.nudAAPLShortCost.DecimalPlaces = 2;
            this.nudAAPLShortCost.Maximum = 999999;
            this.nudAAPLShortCost.Value = 0.00M;
            this.grpPositions.Controls.Add(this.nudAAPLShortCost);

            // MSFT row
            this.lblMSFT = new System.Windows.Forms.Label();
            this.lblMSFT.Text = "MSFT";
            this.lblMSFT.Location = new System.Drawing.Point(20, 70);
            this.lblMSFT.Size = new System.Drawing.Size(40, 13);
            this.grpPositions.Controls.Add(this.lblMSFT);

            this.nudMSFTLong = new System.Windows.Forms.NumericUpDown();
            this.nudMSFTLong.Location = new System.Drawing.Point(100, 68);
            this.nudMSFTLong.Size = new System.Drawing.Size(60, 20);
            this.nudMSFTLong.Maximum = 999999;
            this.grpPositions.Controls.Add(this.nudMSFTLong);

            this.nudMSFTShort = new System.Windows.Forms.NumericUpDown();
            this.nudMSFTShort.Location = new System.Drawing.Point(180, 68);
            this.nudMSFTShort.Size = new System.Drawing.Size(60, 20);
            this.nudMSFTShort.Maximum = 999999;
            this.grpPositions.Controls.Add(this.nudMSFTShort);

            this.nudMSFTLongCost = new System.Windows.Forms.NumericUpDown();
            this.nudMSFTLongCost.Location = new System.Drawing.Point(260, 68);
            this.nudMSFTLongCost.Size = new System.Drawing.Size(80, 20);
            this.nudMSFTLongCost.DecimalPlaces = 2;
            this.nudMSFTLongCost.Maximum = 999999;
            this.nudMSFTLongCost.Value = 0.00M;
            this.grpPositions.Controls.Add(this.nudMSFTLongCost);

            this.nudMSFTShortCost = new System.Windows.Forms.NumericUpDown();
            this.nudMSFTShortCost.Location = new System.Drawing.Point(350, 68);
            this.nudMSFTShortCost.Size = new System.Drawing.Size(80, 20);
            this.nudMSFTShortCost.DecimalPlaces = 2;
            this.nudMSFTShortCost.Maximum = 999999;
            this.nudMSFTShortCost.Value = 0.00M;
            this.grpPositions.Controls.Add(this.nudMSFTShortCost);

            // TSLA row
            this.lblTSLA = new System.Windows.Forms.Label();
            this.lblTSLA.Text = "TSLA";
            this.lblTSLA.Location = new System.Drawing.Point(20, 95);
            this.lblTSLA.Size = new System.Drawing.Size(40, 13);
            this.grpPositions.Controls.Add(this.lblTSLA);

            this.nudTSLALong = new System.Windows.Forms.NumericUpDown();
            this.nudTSLALong.Location = new System.Drawing.Point(100, 93);
            this.nudTSLALong.Size = new System.Drawing.Size(60, 20);
            this.nudTSLALong.Maximum = 999999;
            this.grpPositions.Controls.Add(this.nudTSLALong);

            this.nudTSLAShort = new System.Windows.Forms.NumericUpDown();
            this.nudTSLAShort.Location = new System.Drawing.Point(180, 93);
            this.nudTSLAShort.Size = new System.Drawing.Size(60, 20);
            this.nudTSLAShort.Maximum = 999999;
            this.nudTSLAShort.Value = 0;
            this.grpPositions.Controls.Add(this.nudTSLAShort);

            this.nudTSLALongCost = new System.Windows.Forms.NumericUpDown();
            this.nudTSLALongCost.Location = new System.Drawing.Point(260, 93);
            this.nudTSLALongCost.Size = new System.Drawing.Size(80, 20);
            this.nudTSLALongCost.DecimalPlaces = 2;
            this.nudTSLALongCost.Maximum = 999999;
            this.grpPositions.Controls.Add(this.nudTSLALongCost);

            this.nudTSLAShortCost = new System.Windows.Forms.NumericUpDown();
            this.nudTSLAShortCost.Location = new System.Drawing.Point(350, 93);
            this.nudTSLAShortCost.Size = new System.Drawing.Size(80, 20);
            this.nudTSLAShortCost.DecimalPlaces = 2;
            this.nudTSLAShortCost.Maximum = 999999;
            this.nudTSLAShortCost.Value = 0.00M;
            this.grpPositions.Controls.Add(this.nudTSLAShortCost);

            // NVDA row
            this.lblNVDA = new System.Windows.Forms.Label();
            this.lblNVDA.Text = "NVDA";
            this.lblNVDA.Location = new System.Drawing.Point(20, 120);
            this.lblNVDA.Size = new System.Drawing.Size(40, 13);
            this.grpPositions.Controls.Add(this.lblNVDA);

            this.nudNVDALong = new System.Windows.Forms.NumericUpDown();
            this.nudNVDALong.Location = new System.Drawing.Point(100, 118);
            this.nudNVDALong.Size = new System.Drawing.Size(60, 20);
            this.nudNVDALong.Maximum = 999999;
            this.nudNVDALong.Value = 0;
            this.grpPositions.Controls.Add(this.nudNVDALong);

            this.nudNVDAShort = new System.Windows.Forms.NumericUpDown();
            this.nudNVDAShort.Location = new System.Drawing.Point(180, 118);
            this.nudNVDAShort.Size = new System.Drawing.Size(60, 20);
            this.nudNVDAShort.Maximum = 999999;
            this.grpPositions.Controls.Add(this.nudNVDAShort);

            this.nudNVDALongCost = new System.Windows.Forms.NumericUpDown();
            this.nudNVDALongCost.Location = new System.Drawing.Point(260, 118);
            this.nudNVDALongCost.Size = new System.Drawing.Size(80, 20);
            this.nudNVDALongCost.DecimalPlaces = 2;
            this.nudNVDALongCost.Maximum = 999999;
            this.nudNVDALongCost.Value = 0.00M;
            this.grpPositions.Controls.Add(this.nudNVDALongCost);

            this.nudNVDAShortCost = new System.Windows.Forms.NumericUpDown();
            this.nudNVDAShortCost.Location = new System.Drawing.Point(350, 118);
            this.nudNVDAShortCost.Size = new System.Drawing.Size(80, 20);
            this.nudNVDAShortCost.DecimalPlaces = 2;
            this.nudNVDAShortCost.Maximum = 999999;
            this.grpPositions.Controls.Add(this.nudNVDAShortCost);
        }
    }
}