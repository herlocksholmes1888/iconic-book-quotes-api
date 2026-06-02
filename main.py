from fastapi import FastAPI, HTTPException
from database import run_bigquery 

app = FastAPI()

# GET 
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
    

# TODO: Figure out a way to make it so that all of these similar logics
# are ultimately modularized instead of repeated over and over again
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
    
@app.get('/quotes/author/{author_name}')
def get_quotes_by_author(author_name: str): 
    try: 
        sql_query = f'SELECT * FROM `mythical-sky-473716-a0.1.quotes` WHERE author = "{author_name}"'
        query_results = run_bigquery(sql_query)

        if len(query_results) == 0:
            raise HTTPException(status_code=404, detail="No quotes were found for the specified author.")
        
        return query_results[0]
    except HTTPException as http_err:
        raise http_err 
    except Exception:
        raise HTTPException(status_code=500, detail="Server error while fetching quotes by author.")
    
@app.get('/quotes/book/{book_title}')
def get_quotes_by_book(book_title: str):
    try:
        sql_query = f'SELECT * FROM `mythical-sky-473716-a0.1.quotes` WHERE book = "{book_title}"'
        query_results = run_bigquery(sql_query)

        if len(query_results) == 0:
            raise HTTPException(status_code=404, detail="No quotes were found for the specified book.")

        return query_results[0]
    except HTTPException as http_err:
        raise http_err
    except Exception:
        raise HTTPException(status_code=500, detail="Server error while fetching quotes by book.")
    
# POST

# PUT

# DELETE