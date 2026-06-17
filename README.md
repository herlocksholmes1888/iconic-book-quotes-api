# Iconic Quotes from Books API 📚
A simple API built with FastAPI that serves iconic, memorable lines from both classic and modern literature. 

Warning: Google Big Query requires a biling account so that DML operations are possible. As I am currently unemployed, I do not have the money for that and therefore most of the operations are going to return a 403 Error. For this reason, only the GET routes are functional. 

This project was created with the sole purpose to learn how to connect an application to Google Big Query and to familiarize myself with FastAPI's syntax. 

# Features 
- 🎲 Get random quotes from famous books

# 🔗 Currently Functional Endpoints
`GET /quote` 
`GET /quote/random`
`GET /quote/{quote_id}`
`GET /quote/author/{author_name}`
`GET /quote/book/{book_title}`

Endpoints to be added: POST /quotes

# 📩 Example Response 

{
    "quote": "Power is neither good nor evil, but its user makes it so.",
    "author": "Erin Hunter",
    "book": "Warrior Cats: Into the Wild"
}