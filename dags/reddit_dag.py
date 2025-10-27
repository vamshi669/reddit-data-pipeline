from airflow import DAG
from datetime import datetime
import os
import sys
from airflow.operators.python import PythonOperator

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from pipelines.reddit_pipeline import reddit_pipeline



default_args = {
    'owner': 'vamshi',
    'start_date': datetime(year=2025, month=10, day=22)
}
file_postfix = datetime.now().strftime("%Y%m%d")

dag = DAG(
    dag_id='etl_reddit_pipeline',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False,
    tags = ['reddit','etl','pipeline']
)

#extraction from reddit 
extract = PythonOperator(
    task_id = 'reddit_extraction',
    python_collable = reddit_pipeline,
    op_kwargs = {
        'file_name' : f'reddit_{file_postfix}',
        'subreddit' : 'dataengineering',
        'time_filter' : 'day', 
        'limit' : 100
    }
)

#upload to s3