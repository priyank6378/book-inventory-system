from sqlmodel import SQLModel, Field


class BookBase(SQLModel) :
    title: str
    author: str
    isbn: str
    genre: str
    price: float
    stock: int = Field(ge=0)

class Book(BookBase, table=True):
    __tablename__ = "books"

    id: int | None = Field(default=None, primary_key=True)
    