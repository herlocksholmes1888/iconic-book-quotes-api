import os
from google.cloud import bigquery

os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = './.env/service-account.json'

client = bigquery.Client()

# É possível adicionar tipagem ao Python a partir da versão 3.5
# A função abaixo tem a tipagem de entrada (sql_query: str) e uma tipagem de saída (-> list),
# a fim de minimizar TypeErrors
def run_bigquery(sql_query: str) -> list:
    try:
        query_results = client.query(sql_query).result()
        return [dict(row) for row in query_results]
    except Exception as e:
        print(f"Erro ao executar query no BigQuery: {e}")
        raise e