import pandas as pd
import mysql.connector
from mysql.connector import Error
import os
import sys
import numpy as np

def load_data(symbol):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(script_dir, '..', 'data')
    input_path = os.path.join(data_dir, f'{symbol}_processed.csv')
    if not os.path.exists(input_path):
        print(f"File not found: {input_path}")
        return
    
    df = pd.read_csv(input_path)
    # Replace NaN with None for MySQL NULL
    df = df.replace({np.nan: None})
    
    connection = None
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='stock_db',
            user='root',
            password='Pavan@123'
        )


        
        if connection.is_connected():
            cursor = connection.cursor()
            
            for _, row in df.iterrows():
                sql = """INSERT INTO stock_data 
                         (symbol, date, open, high, low, close, volume, daily_return, sma_7) 
                         VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                         ON DUPLICATE KEY UPDATE 
                         open=VALUES(open), high=VALUES(high), low=VALUES(low), 
                         close=VALUES(close), volume=VALUES(volume), 
                         daily_return=VALUES(daily_return), sma_7=VALUES(sma_7)"""
                
                # Convert timestamp to string date
                date_str = pd.to_datetime(row['date']).strftime('%Y-%m-%d')
                
                cursor.execute(sql, (
                    row['symbol'], date_str, row['open'], row['high'], 
                    row['low'], row['close'], row['volume'], 
                    row['daily_return'], row['sma_7']
                ))
            
            connection.commit()
            print(f"Successfully loaded {len(df)} rows for {symbol} into MySQL.")
            
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    symbol = sys.argv[1] if len(sys.argv) > 1 else 'AAPL'
    load_data(symbol)
