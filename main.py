from fastapi import FastAPI

app = FastAPI()

quotes = [
    {
        "id": 1,
        "author": "Erin Hunter",
        "quote": "Power is neither good nor evil, but its user makes it so.",
        "book": "Warrior Cats: Into the Wild"
    },
    {
        "id": 2,
        "author": "Fyodor Dostoevsky",
        "quote": "I speak, and therefore I do nothing.",
        "book": "Crime and Punishment"
    },
    {
        "id": 3,
        "author": "Ariano Suassuna",
        "quote": "Because everything that lives, dies.",
        "book": "O Auto da Compadecida"
    },
    {
        "id": 4,
        "author": "Harlan Ellison",
        "quote": "Let me tell you how much I've come to hate you from the moment I began to live.",
        "book": "I Have No Mouth, and I Must Scream"
    },
    {
        "id": 5,
        "author": "Arthur Conan Doyle",
        "quote": "When you have eliminated the impossible, whatever remains, however improbable, must be the truth.",
        "book": "The Sign of the Four"
    },
    {
        "id": 6,
        "author": "Homer",
        "quote": "Sing, O Muse, of the rage of Achilles, son of Peleus, that brought countless ills upon the Achaeans.",
        "book": "The Iliad"
    }
]

@app.get('/')
def home(): 
    return {"message": "Welcome to the Iconic Book Quotes API!"}

@app.get('/quotes')
def get_quotes():
    return quotes

@app.get('/quotes/random')
def get_random_quote():
    import random 
    return random.choice(quotes)
