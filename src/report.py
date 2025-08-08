import pandas as pd
import matplotlib.pyplot as plt
import os
import sys

def generate_performance_report(backtest_results_path, data_path, output_path):
    """
    Generates a performance report plot and saves it to a file.

    Args:
        backtest_results_path (str): Path to the backtest results CSV file.
        data_path (str): Path to the original historical data CSV file.
        output_path (str): Path to save the generated plot.
    """
    print("Generating performance report...")
    try:
        # Load the backtest results, assuming the correct headers are in the first row.
        portfolio = pd.read_csv(backtest_results_path)
        
        # Check for and remove the extra 'SPY' header line if it exists.
        if not portfolio.empty and 'Date' in portfolio.columns and str(portfolio['Date'].iloc[0]) == 'SPY':
            portfolio = portfolio.iloc[1:].copy()
        
        # Convert 'Date' to datetime and set it as the index.
        portfolio['Date'] = pd.to_datetime(portfolio['Date'])
        portfolio.set_index('Date', inplace=True)
        # Ensure the index is sorted immediately after setting it.
        portfolio.sort_index(inplace=True)
        
        # Load the original historical data for comparison.
        data = pd.read_csv(data_path)
        
        # Clean the historical data file as well.
        if not data.empty and 'Date' in data.columns and str(data['Date'].iloc[0]) == 'SPY':
            data = data.iloc[1:].copy()

        # Convert 'Date' to datetime and set it as the index.
        data['Date'] = pd.to_datetime(data['Date'])
        data.set_index('Date', inplace=True)
        # Ensure the index is sorted immediately after setting it.
        data.sort_index(inplace=True)

        # Align the dataframes by their common index.
        common_index = portfolio.index.intersection(data.index)
        portfolio = portfolio.loc[common_index]
        data = data.loc[common_index]
        
        # Ensure the dataframes are sorted before any calculations.
        portfolio.sort_index(inplace=True)
        data.sort_index(inplace=True)

        # Ensure 'Close' is a numeric type
        data['Close'] = pd.to_numeric(data['Close'])

        # Calculate the cumulative returns for the benchmark (e.g., Buy and Hold)
        data['buy_and_hold'] = (1 + data['Close'].pct_change()).cumprod()
        
        # Calculate the total portfolio value for the buy and hold strategy
        initial_capital = 10000.0
        data['buy_and_hold_value'] = initial_capital * data['buy_and_hold']

        # Determine the directory for the output file, defaulting to the current directory if none is specified.
        output_dir = os.path.dirname(output_path)
        if output_dir == '':
            output_dir = '.'
        os.makedirs(output_dir, exist_ok=True)
        
        # Create the plot
        plt.figure(figsize=(12, 8))
        plt.plot(portfolio['total_portfolio_value'], label='Strategy Performance')
        plt.plot(data['buy_and_hold_value'], label='Buy & Hold Benchmark')
        
        plt.title('Strategy vs. Buy & Hold Performance')
        plt.xlabel('Date')
        plt.ylabel('Portfolio Value ($)')
        plt.legend()
        plt.grid(True)
        
        # Save the plot to a file
        plt.savefig(output_path)
        print(f"Performance report saved to {output_path}")

    except Exception as e:
        print(f"An error occurred during report generation: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 3:
        backtest_results_path = sys.argv[1]
        data_path = sys.argv[2]
        output_path = sys.argv[3]
        generate_performance_report(backtest_results_path, data_path, output_path)
    else:
        print("Usage: python report.py <backtest_results_path> <data_path> <output_path>")
        sys.exit(1)
