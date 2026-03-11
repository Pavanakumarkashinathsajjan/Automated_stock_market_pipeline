import pandas as pd
import os
import sys

def transform_data(symbol):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(script_dir, '..', 'data')
    input_path = os.path.join(data_dir, f'{symbol}_raw.csv')
    if not os.path.exists(input_path):
        print(f"File not found: {input_path}")
        return None
    
    print(f"Transforming data for {symbol}...")
    df = pd.read_csv(input_path)
    
    # Sort by date
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')
    
    # Calculate Daily Return
    df['daily_return'] = df['close'].pct_change()
    
    # Calculate 7-day Simple Moving Average (SMA)
    df['sma_7'] = df['close'].rolling(window=7).mean()
    
    output_path = os.path.join(data_dir, f'{symbol}_processed.csv')

    df.to_csv(output_path, index=False)
    print(f"Transformed data saved to {output_path}")
    return output_path

if __name__ == "__main__":
    symbol = sys.argv[1] if len(sys.argv) > 1 else 'AAPL'
    transform_data(symbol)
