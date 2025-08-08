#!/bin/bash

# A simple Bash script to run the algorithmic trading simulator workflow.

# --- Configuration ---
TICKER="SPY"
START_DATE="2010-01-01"
END_DATE="2020-12-31"

DATA_DIR="data"
SRC_DIR="src"
DATA_FILE="${DATA_DIR}/${TICKER}_historical_data.csv"
BACKTEST_RESULTS_FILE="${DATA_DIR}/backtest_results.csv"
REPORT_FILE="portfolio_performance.png"

# --- Main Workflow ---

echo "Starting the trading simulator workflow..."

# 1. Fetch historical data
echo "Step 1: Fetching data..."
python "${SRC_DIR}/fetch_data.py" "${TICKER}" "${START_DATE}" "${END_DATE}" "${DATA_FILE}"

# Check if data fetching was successful
if [ ! -f "${DATA_FILE}" ]; then
    echo "Error: Data file not found. Exiting."
    exit 1
fi

# 2. Run the backtest and save results
echo "Step 2: Running backtest..."
# Pass both the data file and the output file to the backtest script
python "${SRC_DIR}/backtest.py" "${DATA_FILE}" "${BACKTEST_RESULTS_FILE}"

# Check if backtest was successful
if [ ! -f "${BACKTEST_RESULTS_FILE}" ]; then
    echo "Error: Backtest results file not found. Please check backtest.py."
    exit 1
fi

# 3. Generate the report
echo "Step 3: Generating performance report..."
# Pass both backtest results and historical data paths to the report script
python "${SRC_DIR}/report.py" "${BACKTEST_RESULTS_FILE}" "${DATA_FILE}" "${REPORT_FILE}"

echo "Workflow finished! Check '${REPORT_FILE}' for the results."