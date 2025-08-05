from sqlmodel import create_engine, Session, select, func
from fastapi import FastAPI, Depends, Path
from typing import Annotated
import dotenv
import os
import datetime

from application.models.book import Book, BookBase
from application.models.sold import Sold

from application.controller.sold_controller import sell_book_helper
from application.db.database import get_session
from application.endpoints import books_endpoint, sales_endpoint

app = FastAPI()
app.include_router(books_endpoint.router)
app.include_router(sales_endpoint.router)

SessionDep = Annotated[Session, Depends(get_session)]

