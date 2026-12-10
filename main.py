from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Book(BaseModel):
    title: str
    author: str
    year: int


books = []


@app.get("/books")
def list_books():
    return books


@app.post("/books")
def add_book(new_book: book):
    books.append(new_book)
    print(books)
    return new_book


@app.get("/books/{index}")
def get_book(index: int):
    if index < len(books):
        return books[index]
    else:
        return {"message": "not found"}


@app.delete("/books/{index}")
def delete_book(index: int):
    books.pop(index)
    return {"deleted":True}