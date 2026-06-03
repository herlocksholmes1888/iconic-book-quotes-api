from fastapi import FastAPI, HTTPException
from auth import run_bigquery 
import services 

app = FastAPI()

# GET 
@app.get('/quote')
def get_quotes():
    return services.fetch_all_quotes()

@app.get('/quote/random')
def get_random_quote():
    return services.fetch_random_quote()

@app.get('quote/{quote_id}')
def get_quote_by_id(quote_id: int):
    return services.fetch_quote_by_id(quote_id)
    
@app.get('/quote/author/{author_name}')
def get_quotes_by_author(author_name: str): 
    return services.fetch_quotes_by_author(author_name)
    
@app.get('quote/book/{book_title}')
def get_quotes_by_book(book_title: str):
    return services.fetch_quotes_by_book(book_title)
    
# POST
# TODO: According to the error given by Google BigQuery, Free Tier does not support DML operations on database
# There must be an alternative database in which we may store DML operations to further test this API.
# However!!! it appears that the code itself is correct, as the return is 403 instead of a 5XX type error
@app.post('/quote')
def create_quote(quote: dict):
    return services.create_quote(quote)

# PUT

# DELETE