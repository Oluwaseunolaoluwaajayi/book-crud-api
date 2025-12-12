# app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="My Book CRUD API")

# Model MUST come before using it
class Book(BaseModel):
    title: str
    author: str
    year: int

# Now it's safe to use Book in the type hint
books_db: List[Book] = []


@app.get("/")
def home():
    return {"message": "Welcome to the Book CRUD API!", "docs": "/docs"}


# CREATE
@app.post("/books/", status_code=201)
def create_book(book: Book):
    books_db.append(book)
    return {"id": len(books_db) - 1, "book": book}


# READ ALL
@app.get("/books/")
def get_books():
    return [{"id": i, **b.model_dump()} for i, b in enumerate(books_db)]


# READ ONE
@app.get("/books/{book_id}")
def get_book(book_id: int):
    if 0 <= book_id < len(books_db):
        return {"id": book_id, **books_db[book_id].model_dump()}
    raise HTTPException(status_code=404, detail="Book not found")


# UPDATE
@app.put("/books/{book_id}")
def update_book(book_id: int, book: Book):
    if 0 <= book_id < len(books_db):
        books_db[book_id] = book
        return {"id": book_id, "book": book}
    raise HTTPException(status_code=404, detail="Book not found")


# DELETE
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    if 0 <= book_id < len(books_db):
        removed = books_db.pop(book_id)
        return {"message": "Book deleted", "book": removed}
    raise HTTPException(status_code=404, detail="Book not found")