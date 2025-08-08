import pandas as pd

class MovingAverageCrossover:
    """
    Implements a simple moving average crossover trading strategy.
    
    A buy signal is generated when the short-term moving average crosses above the 
    long-term moving average. A sell signal is generated when the short-term 
    moving average crosses below the long-term moving average.
    """

    def __init__(self, short_window=40, long_window=100):
        """
        Initializes the strategy with window sizes for the moving averages.

        Args:
            short_window (int): The number of days for the short-term moving average.
            long_window (int): The number of days for the long-term moving average.
        """
        self.short_window = short_window
        self.long_window = long_window

    def generate_signals(self, data):
        """
        Generates buy and sell signals based on the moving average crossover.

        Args:
            data (pd.DataFrame): A DataFrame with at least a 'Close' column.

        Returns:
            pd.DataFrame: A DataFrame with 'signal' and 'positions' columns.
        """
        print("Generating signals using Moving Average Crossover strategy...")
        signals = pd.DataFrame(index=data.index)
        signals['signal'] = 0.0

        # Calculate short-term and long-term moving averages
        signals['short_mavg'] = data['Close'].rolling(window=self.short_window, min_periods=1, center=False).mean()
        signals['long_mavg'] = data['Close'].rolling(window=self.long_window, min_periods=1, center=False).mean()

        # Generate signals: 1 for buy, -1 for sell
        # Convert boolean results to integers to avoid the FutureWarning
        signals.loc[signals.index[self.long_window:], 'signal'] = (
            signals['short_mavg'][self.long_window:] > signals['long_mavg'][self.long_window:]
        ).astype(int)
        signals['positions'] = signals['signal'].diff()

        return signals
