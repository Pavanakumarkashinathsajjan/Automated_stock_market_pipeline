import yfinance as yf
import pandas as pd
import os
import sys

def extract_data(symbol, period='1mo'):
    print(f"Extracting data for {symbol}...")
    stock = yf.Ticker(symbol)
    df = stock.history(period=period)
    
    if df.empty:
        print(f"No data found for {symbol}")
        return None
    
    df.reset_index(inplace=True)
    df['symbol'] = symbol
    
    # Standardize column names
    df.columns = [c.lower() for c in df.columns]
    
    # Ensure data directory exists
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(script_dir, '..', 'data')
    os.makedirs(data_dir, exist_ok=True)
    
    output_path = os.path.join(data_dir, f'{symbol}_raw.csv')

    df.to_csv(output_path, index=False)
    print(f"Data saved to {output_path}")
    return output_path

if __name__ == "__main__":
    symbol = sys.argv[1] if len(sys.argv) > 1 else 'AAPL'
    extract_data(symbol)
