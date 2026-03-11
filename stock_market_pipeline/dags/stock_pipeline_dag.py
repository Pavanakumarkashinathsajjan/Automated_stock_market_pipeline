from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago
from datetime import timedelta
import sys
import os

# Add scripts directory to path (Robust resolution)
dag_dir = os.path.dirname(os.path.abspath(__file__))
possible_paths = [
    os.path.join(dag_dir, '..', 'scripts'),
    os.path.join(dag_dir, '..', '..', 'scripts'),
    '/home/nineleaps/Downloads/stock_market_Pipeline_project/stock_market_pipeline/scripts'
]
for path in possible_paths:
    abs_path = os.path.abspath(path)
    if os.path.isdir(abs_path) and abs_path not in sys.path:
        sys.path.append(abs_path)


from extract_stock_data import extract_data
from transform_stock_data import transform_data
from load_stock_data import load_data

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': days_ago(1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    dag_id = 'stock_market_pipeline',
    default_args=default_args,
    description='A simple stock market data pipeline',
    schedule_interval=timedelta(days=1),
)

def extract_task(**kwargs):
    symbol = kwargs.get('symbol', 'AAPL')
    return extract_data(symbol)

def transform_task(**kwargs):
    symbol = kwargs.get('symbol', 'AAPL')
    return transform_data(symbol)

def load_task(**kwargs):
    symbol = kwargs.get('symbol', 'AAPL')
    return load_data(symbol)

extract_op = PythonOperator(
    task_id='extract_stock_data',
    python_callable=extract_task,
    op_kwargs={'symbol': 'AAPL'},
    dag=dag,
)

transform_op = PythonOperator(
    task_id='transform_stock_data',
    python_callable=transform_task,
    op_kwargs={'symbol': 'AAPL'},
    dag=dag,
)

load_op = PythonOperator(
    task_id='load_stock_data',
    python_callable=load_task,
    op_kwargs={'symbol': 'AAPL'},
    dag=dag,
)

extract_op >> transform_op >> load_op
