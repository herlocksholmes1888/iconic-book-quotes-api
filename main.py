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
        raise HTTPException(status_code=500, detail="Server error while fetching quotes.")

@app.get('/quotes/random')
def get_random_quote():
    try: 
        sql_query = 'SELECT * FROM `mythical-sky-473716-a0.1.quotes` ORDER BY RAND() LIMIT 1'
        return run_bigquery(sql_query)
    except Exception:
        raise HTTPException(status_code=500, detail="Server error while fetching a random quote.")
    
@app.get('/quotes/{quote_id}')
def get_quote_by_id(quote_id: int):
    try:
        sql_query = f'SELECT * FROM `mythical-sky-473716-a0.1.quotes` WHERE id = {quote_id}'
        query_results = run_bigquery(sql_query)

        if len(query_results) == 0:
            raise HTTPException(status_code=404, detail="Quote not found.")
    
        return query_results[0]
    # Se o bloco except for do tipo HTTPException,
    # significa que a exceção ocorreu dentro do bloco if
    except HTTPException as http_err:
        raise http_err
    # Se o erro não ocorreu no bloco if, então
    # ele será enviado para este bloco genérico
    except Exception:
        raise HTTPException(status_code=500, detail="Server error while fetching the quote by ID.")
