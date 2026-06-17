from fastapi import HTTPException
from auth import run_bigquery 
from google.cloud.exceptions import GoogleCloudError

BASE_QUERY = "SELECT * FROM `mythical-sky-473716-a0.1.quotes`"


# Error Handler function
def handle_bigquery_error(e: Exception, detail: str): 
    if isinstance(e, HTTPException):
        raise e 
    
    if isinstance(e, GoogleCloudError):
        google_error_status = e.code 
        google_error_detail = e.message
        raise HTTPException(status_code=google_error_status, detail=f"Google Cloud error: {google_error_detail}")
    
    raise HTTPException(status_code=500, detail=detail)


# GET
def fetch_all_quotes():
    try:
        return run_bigquery(BASE_QUERY)
    except Exception as e:
        handle_bigquery_error(e, "Server error while fetching all quotes.")


def fetch_random_quote():
    try: 
        sql_query = f"{BASE_QUERY} ORDER BY RAND() LIMIT 1"
        return run_bigquery(sql_query)
    except Exception as e:
        handle_bigquery_error(e, "Server error while fetching a random quote.")


def fetch_quote_by_id(quote_id: int):
    try:
        sql_query = f"{BASE_QUERY} WHERE id = {quote_id}"
        query_results = run_bigquery(sql_query)

        if not query_results:
            raise HTTPException(status_code=404, detail="Quote not found.")
        return query_results[0]
    except Exception as e:
        handle_bigquery_error(e, "Server error while fetching the quote by ID.")


def fetch_quotes_by_author(author_name: str): 
    try: 
        sql_query = f"{BASE_QUERY} WHERE author = '{author_name}'"
        query_results = run_bigquery(sql_query)

        if not query_results:
            raise HTTPException(status_code=404, detail="No quotes were found for the specified author.")
        return query_results[0]
    except Exception as e:
        handle_bigquery_error(e, "Server error while fetching quotes by author.")


def fetch_quotes_by_book(book_title: str):
    try:
        sql_query = f"{BASE_QUERY} WHERE book = '{book_title}'"
        query_results = run_bigquery(sql_query)

        if not query_results:
            raise HTTPException(status_code=404, detail="No quotes were found for the specified book.")
        return query_results[0]
    except Exception as e:
        handle_bigquery_error(e, "Server error while fetching quotes by book.")

    
# POST
def create_quote(quote: dict):
    try:
        sql_query = f"""
            INSERT INTO `mythical-sky-473716-a0.1.quotes` (quote, author, book)
            VALUES ('{quote['quote']}', '{quote['author']}', '{quote['book']}')
        """
        run_bigquery(sql_query)
        return {"message": "Quote created successfully."}
    except Exception as e:
        handle_bigquery_error(e, "Server error while creating the quote.")

    
# PUT
def update_quote(quote_id: int, quote: dict):
    try:
        sql_query = f"""
            UPDATE `mythical-sky-473716-a0.1.quotes`
            SET quote = '{quote['quote']}', author = '{quote['author']}', book = '{quote['book']}'
            WHERE id = {quote_id}
        """
        run_bigquery(sql_query)
        return {"message": "Quote updated successfully."}
    except Exception as e:
        handle_bigquery_error(e, "Server error while updating the quote.")


# DELETE
def delete_quote(quote_id: int):
    try:
        sql_query = f"""
            DELETE FROM `mythical-sky-473716-a0.1.quotes`
            WHERE id = {quote_id}
        """
        run_bigquery(sql_query)
        return {"message": "Quote deleted successfully."}
    except Exception as e:
        handle_bigquery_error(e, "Server error while deleting the quote.")