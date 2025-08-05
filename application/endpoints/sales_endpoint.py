from fastapi import APIRouter, Depends, Path
from sqlmodel import select, Session
from typing import Annotated
import datetime

from application.controller.sold_controller import sell_book_helper
from application.db.database import get_session
from application.models.sold import Sold

SessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter(
    prefix="/sell",
    tags=['sold']
)

@router.post("/{book_id}")
async def sell_book(book_id: Annotated[int, Path(ge=1)], 
                    session: SessionDep,
                    customer_name: str | None = None,
                    customer_email: str | None = None,
                    customer_phone: str | None = None
                    ) : 
    transaction = await sell_book_helper(session, book_id, customer_name, customer_email, customer_phone)

    if transaction == None:
        return "Book not available in stock"
    return transaction


@router.get("/sales-data/{date}")
async def get_sales_for_date(date: datetime.datetime, session: SessionDep) : 
    statement = select(Sold).where(Sold.date.between(date, date + datetime.timedelta(days=1)))

    data = session.exec(statement).all()
    return data