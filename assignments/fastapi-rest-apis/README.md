# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a REST API for a small book catalog using FastAPI. Practice defining routes, working with JSON and HTTP status codes, and validating request data.

## 📝 Tasks

### 🛠️ List and Retrieve Books

#### Description
Open the starter file, `starter_code.py`, in your assignment folder. In a Python virtual environment, run `python -m pip install fastapi uvicorn`, then run `python -m uvicorn starter_code:app --reload` from that folder. Use the sample catalog in the starter file to build two read-only endpoints.

#### Requirements
Completed program should:

- Return `200 OK` and a JSON array of books from `GET /books`. Each book should include `id`, `title`, and `author`.
- Return `200 OK` and one book from `GET /books/{book_id}` when the integer ID exists.
- Return `404 Not Found` when a valid integer ID is not in the catalog.

### 🛠️ Add and Validate a Book

#### Description
Add a `POST /books` endpoint that uses a Pydantic model to validate the request body. Keep the catalog in memory; the books you add may disappear when the server restarts.

#### Requirements
Completed program should:

- Accept a JSON object with required `title` and `author` fields, such as `{"title": "The Hobbit", "author": "J. R. R. Tolkien"}`.
- Return `201 Created` with the new book, including a unique integer `id` assigned by the server.
- Return `422 Unprocessable Entity` without adding a book if `title` or `author` is missing or empty.
- Make a successfully added book available through both `GET` endpoints.
- Let you verify the above cases from FastAPI's interactive docs at <http://127.0.0.1:8000/docs>.
