import yfinance as yf
import pandas as pd
import os
import warnings

def fetch_historical_data(ticker, start_date, end_date, output_path):
    """
    Fetches historical stock data from Yahoo Finance and saves it to a clean CSV file.
    
    Args:
        ticker (str): The stock ticker symbol (e.g., 'SPY').
        start_date (str): The start date for the data (e.g., '2010-01-01').
        end_date (str): The end date for the data (e.g., '2020-12-31').
        output_path (str): The path to save the CSV file.
    """
    print(f"Fetching historical data for {ticker} from {start_date} to {end_date}...")
    try:
        # Suppress the specific FutureWarning to clean up the terminal output
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", FutureWarning)
            # Download data using yfinance
            data = yf.download(ticker, start=start_date, end=end_date)
        
        # Reset the index so the 'Date' is a regular column
        data.reset_index(inplace=True)
        
        # Clean the data to ensure it's in the expected format before saving.
        # Drop any columns that are not useful (e.g., 'Unnamed: 0').
        if 'Unnamed: 0' in data.columns:
            data.drop('Unnamed: 0', axis=1, inplace=True)
            
        # Check for the problematic second header line and remove it.
        # This is a more robust check to avoid the "ambiguous truth value" error.
        if not data.empty and 'Date' in data.columns and str(data['Date'].iloc[0]).strip() == ticker.strip():
             data = data.iloc[1:].copy()
        
        # Create the data directory if it doesn't exist
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Save the cleaned data to a CSV file
        data.to_csv(output_path, index=False)
        
        print(f"Data saved to {output_path}")

    except Exception as e:
        print(f"An error occurred while fetching data: {e}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 4:
        ticker = sys.argv[1]
        start_date = sys.argv[2]
        end_date = sys.argv[3]
        output_path = sys.argv[4]
        fetch_historical_data(ticker, start_date, end_date, output_path)
    else:
        print("Usage: python fetch_data.py <ticker> <start_date> <end_date> <output_path>")
        sys.exit(1)
