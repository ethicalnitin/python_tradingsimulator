import pandas as pd
from strategy import MovingAverageCrossover
import os

def backtest_strategy(data_path, output_path):
    """
    Runs a backtest on a trading strategy using historical data and saves the results.

    Args:
        data_path (str): The path to the historical data CSV file.
        output_path (str): The path to save the backtest results CSV file.

    Returns:
        pd.DataFrame: A DataFrame containing the backtest results.
    """
    print("Running backtest...")
    try:
        # Load the data, assuming the correct headers are in the first row.
        data = pd.read_csv(data_path)
        
        # Directly skip the second row of the data, which is at index 0 of the DataFrame.
        # This resolves the issue with the extra 'SPY,SPY...' line.
        data = data.iloc[1:].copy()

        # Now, correctly parse the 'Date' column and set it as the index.
        data['Date'] = pd.to_datetime(data['Date'])
        data.set_index('Date', inplace=True)
        
        # Explicitly convert the 'Close' column to a numeric type
        data['Close'] = pd.to_numeric(data['Close'])
        
        # Initialize the strategy
        strategy = MovingAverageCrossover()
        
        # Generate trading signals
        signals = strategy.generate_signals(data)
        
        # Create a DataFrame to hold portfolio value
        portfolio = pd.DataFrame(index=signals.index)
        portfolio['positions'] = signals['positions']
        portfolio['market_returns'] = data['Close'].pct_change()
        
        # Assume an initial capital of $10,000
        initial_capital = float(10000.0)
        
        # Calculate daily portfolio returns
        portfolio['strategy_returns'] = portfolio['market_returns'] * signals['signal'].shift(1)
        
        # Calculate the cumulative returns
        portfolio['cumulative_returns'] = (1 + portfolio['strategy_returns']).cumprod()
        portfolio['total_portfolio_value'] = initial_capital * portfolio['cumulative_returns']
        
        # Save the backtest results to a CSV file
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        portfolio.to_csv(output_path)
        
        print(f"Backtest complete. Results saved to {output_path}")
        return portfolio
    except Exception as e:
        print(f"An error occurred during backtesting: {e}")
        return None

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 2:
        data_path = sys.argv[1]
        output_path = sys.argv[2]
        backtest_strategy(data_path, output_path)
    else:
        print("Usage: python backtest.py <data_path> <output_path>")
        sys.exit(1)
