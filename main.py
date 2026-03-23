from fastapi import FastAPI, HTTPException
from schemas import Book

app = FastAPI()

books = []

# Home
@app.get("/")
def home():
    return {"message": "Library Book API Running"}

# Add Book
@app.post("/books")
def add_book(book: Book):
    books.append(book)
    return {"message": "Book Added", "data": book}

# Get All Books
@app.get("/books")
def get_books():
    return books

# Get Book by ID
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

# Update Book
@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for i, book in enumerate(books):
        if book.id == book_id:
            books[i] = updated_book
            return {"message": "Book updated"}
    raise HTTPException(status_code=404, detail="Book not found")

# Delete Book
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for i, book in enumerate(books):
        if book.id == book_id:
            books.pop(i)
            return {"message": "Book deleted"}
    raise HTTPException(status_code=404, detail="Book not found")

# Search Books
@app.get("/search")
def search_books(keyword: str):
    result = [book for book in books if keyword.lower() in book.title.lower()]
    return result

# Sort Books by Price
@app.get("/sort")
def sort_books():
    return sorted(books, key=lambda x: x.price)

# Pagination
@app.get("/paginate")
def paginate(skip: int = 0, limit: int = 2):
    return books[skip: skip + limit]

@app.post("/return/{book_id}")
def return_book(book_id: int):
    for book in books:
        if book.id == book_id:
            book.available = True
            return {"message": "Book returned"}
    return {"error": "Book not found"}

@app.post("/borrow/{book_id}")
def borrow_book(book_id: int):
    for book in books:
        if book.id == book_id:
            if not book.available:
                return {"message": "Book already borrowed"}
            book.available = False
            return {"message": "Book borrowed"}
    return {"error": "Book not found"}

@app.get("/price-filter")
def price_filter(min_price: float, max_price: float):
    return [b for b in books if min_price <= b.price <= max_price]