from .db_tables import Sold, Book
from .init_db import engine

from sqlmodel import Session, select


def get_session():
    with Session(engine) as session:
        yield session


async def sell_book_helper(session: Session,
                           book_id: int,
                           customer_name: str | None = None,
                           customer_email: str | None = None,
                           customer_phone: str | None = None
                           ) :
    # check availability of books and then sell
    book = session.get(Book, book_id)

    if book == None:
        return None
    
    stock = book.stock

    if stock == 0 :
        return None
    else :
        # update the book by reducing the stock by 1
        book.stock -= 1
        session.add(book)
        
        # add book sold transaction
        transaction = Sold(
            book_id = book_id,
            customer_name = customer_name,
            customer_email = customer_email,
            customer_phone = customer_phone
        )
        session.add(transaction)

        session.commit()
        session.refresh(transaction)

        return transaction
