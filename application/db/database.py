from sqlmodel import Session, create_engine
import dotenv
import os

dotenv.load_dotenv()

dotenv.load_dotenv()

user = os.getenv("DB_USERNAME")
pswd = os.getenv("DB_PASSWORD")
db_url = f"mysql+pymysql://{user}:{pswd}@localhost:3306/book_inv"

engine = create_engine(db_url, echo=True)


def get_session():
    with Session(engine) as session:
        yield session


