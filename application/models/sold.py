from sqlmodel import SQLModel, Field
import datetime

class SoldBase(SQLModel):
    book_id: int = Field(foreign_key="books.id")
    date: datetime.datetime = Field(default_factory=datetime.datetime.now)
    customer_name: str | None = None
    customer_email: str | None = None
    customer_phone: str | None = None

class Sold(SoldBase, table=True):
    id: int | None = Field(default=None, primary_key=True)