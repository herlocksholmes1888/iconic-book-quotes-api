import os
from google.cloud import bigquery

os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = './.env/service-account.json'

client = bigquery.Client()

def run_bigquery(sql_query: str) -> list:
    try:
        query_results = client.query(sql_query).result()
        return [dict(row) for row in query_results]
    except Exception as e:
        print(f"Erro ao executar query no BigQuery: {e}")
        raise e