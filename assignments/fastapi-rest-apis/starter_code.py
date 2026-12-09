from fastapi import FastAPI

app = FastAPI()

books = {
    1: {"id": 1, "title": "A Wrinkle in Time", "author": "Madeleine L'Engle"},
    2: {"id": 2, "title": "The Phantom Tollbooth", "author": "Norton Juster"},
}
