from fastapi import FastAPI, HTTPException
from database import run_bigquery 

app = FastAPI()

@app.get('/')
def home(): 
    return { "message": "Welcome to the Iconic Book Quotes API!" }

@app.get('/quotes')
def get_quotes():
    try:
        sql_query = 'SELECT * FROM `mythical-sky-473716-a0.1.quotes`'
        return run_bigquery(sql_query)
    except Exception:
        raise HTTPException(status_code=500, detail="Erro interno ao buscar as frases.")

@app.get('/quotes/random')
def get_random_quote():
    try: 
        sql_query = 'SELECT * FROM `mythical-sky-473716-a0.1.quotes` ORDER BY RAND() LIMIT 1'
        return run_bigquery(sql_query)
    except Exception:
        raise HTTPException(status_code=500, detail="Erro interno ao buscar uma frase aleatória.")
