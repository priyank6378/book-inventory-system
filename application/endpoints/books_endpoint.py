from fastapi import APIRouter, Depends
from typing import Annotated
from sqlmodel import Session, select

from application.db.database import get_session
from application.models.book import Book, BookBase


SessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter(
    prefix="/books",
    tags=['books']
)


@router.post("/add", response_model=BookBase)
async def add_book(book: BookBase, session: SessionDep) : 
    book_db = Book.model_validate(book)
    session.add(book_db)
    session.commit()
    session.refresh(book_db)
    return book_db


@router.get("/")
async def get_books(session: SessionDep) : 
    all_books = session.exec(select(Book)).all()
    return all_books

@router.get('/find/title/{title}')
async def get_book_by_name(title: str, session: SessionDep) : 
    statement = select(Book).where(Book.title == title)
    books_found = session.exec(statement).all()
    return books_found

@router.get('/find/isbn/{isbn}')
async def get_book_by_name(isbn: str, session: SessionDep) : 
    statement = select(Book).where(Book.isbn == isbn)
    books_found = session.exec(statement).all()
    return books_found