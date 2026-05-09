import os
from google.cloud import bigquery
from fastapi import FastAPI

os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = './.env/service-account.json'
client = bigquery.Client()

app = FastAPI()

@app.get('/')
def home(): 
    return { "message": "Welcome to the Iconic Book Quotes API!" }

@app.get('/quotes')
def get_quotes():
    try:
        sql_query = 'SELECT * FROM `mythical-sky-473716-a0.1.quotes`'
        query_results = client.query(sql_query).result()
        rows = [dict(row) for row in query_results]
        return rows
    except Exception as e:
        return { "error": str(e)}

@app.get('/quotes/random')
def get_random_quote():
    try: 
        sql_query = 'SELECT * FROM `mythical-sky-473716-a0.1.quotes` ORDER BY RAND() LIMIT 1'
        query_results = client.query(sql_query).result()
        rows = [dict(row) for row in query_results]
        return rows
    except Exception as e:
        return { "error": str(e)}
