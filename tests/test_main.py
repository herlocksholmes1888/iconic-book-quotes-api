import pytest 
from main import app 

# The client is used to simulate requests to the API endpoints without having to run the server. It allows us to test the functionality of our API in a controlled environment, ensuring that our endpoints are working as expected and returning the correct responses. By using TestClient, we can easily write unit tests for our API and verify that it behaves correctly under different scenarios.

# By using patch, we can mock the behavior of our functions. This allows us to test API endpoints without relying on an actual database connection or external services. This approach helps us ensure that our API endpoints are functioning correctly and can handle different scenarios without making real calls to the database.
from fastapi.testclient import TestClient
from unittest.mock import patch

client = TestClient(app)

# The reason why we must rewrite the same responses both to mock_fetch_all_quotes and to response.json() is because both are testing different layers of our application. The mock_fetch_all_quotes is used to simulate the behavior of the fetch_all_quotes function. By providing a specific response to mock_fetch_all_quotes, we can control what data is returned when the function is called during the test without relying on an actual database connection. This is useful for DML operations, where we shouldn't make changes to the actual database during testing. 

# This is not the case with response.json(), which is used to verify the actual response returned by the API endpoint and whether or not it matches the expected JSON format. 
def test_get_all_quotes():
    with patch('services.fetch_all_quotes') as mock_fetch_all_quotes: 
        mock_fetch_all_quotes.return_value = [{ "id": 11, "quote": "Hell is empty, and all the demons are here", "book": "The Tempest", "author": "William Shakespeare"}]
        response = client.get('/quote')

        assert response.status_code == 200
        assert response.json() == [{ "id": 11, "quote": "Hell is empty, and all the demons are here", "book": "The Tempest", "author": "William Shakespeare"}]

