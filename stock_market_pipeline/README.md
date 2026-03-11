# Stock Market Data Pipeline

Automated Stock Market Data Pipeline using Apache Airflow, Python, and MySQL.

## Features
- **Extraction**: Fetches daily stock data from Yahoo Finance using `yfinance`.
- **Transformation**: Processes raw data to calculate Daily Returns and 7-day Simple Moving Average (SMA) using `pandas`.
- **Loading**: Stores processed data into a MySQL database (`stock_db.stock_data`) with `ON DUPLICATE KEY UPDATE` logic.
- **Orchestration**: Scheduled daily using Apache Airflow.

## Project Structure
```
stock_market_pipeline/
├── airflow/              # Airflow Home (initialized)
├── dags/                 # DAG definitions
│   └── stock_pipeline_dag.py
├── scripts/              # ETL processing scripts
│   ├── extract_stock_data.py
│   ├── transform_stock_data.py
│   └── load_stock_data.py
├── data/                 # Local data storage (raw/processed CSVs)
├── requirements.txt      # Python dependencies
└── README.md
```

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **MySQL Configuration**:
   The `load_stock_data.py` script and MySQL setup use the following credentials:
   - User: `root`
   - Password: `Pavan@123`
   - Database: `stock_db`

   To create the database and table:
   ```bash
   mysql -u root -pPavan@123 -e "CREATE DATABASE IF NOT EXISTS stock_db; USE stock_db; CREATE TABLE IF NOT EXISTS stock_data (id INT AUTO_INCREMENT PRIMARY KEY, symbol VARCHAR(10), date DATE, open FLOAT, high FLOAT, low FLOAT, close FLOAT, volume BIGINT, daily_return FLOAT, sma_7 FLOAT, UNIQUE KEY symbol_date (symbol, date));"
   ```

3. **Initialize Airflow**:
   ```bash
   cd stock_market_pipeline
   export AIRFLOW_HOME=$(pwd)/airflow
   airflow db init
   airflow users create --username admin --firstname admin --lastname admin --role Admin --email admin@example.com --password admin
   ```

4. **Run the Pipeline**:
   ```bash
   export PYTHONPATH=$PYTHONPATH:$(pwd)/scripts
   airflow dags trigger stock_market_pipeline
   ```

## Verification
You can check the data in MySQL:
```bash
mysql -u root -pPavan@123 -e "SELECT * FROM stock_db.stock_data LIMIT 10;"
```
