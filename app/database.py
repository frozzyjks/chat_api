from sqlmodel import create_engine, Session
import os

engine = create_engine(os.getenv("DATABASE_URL"))

def get_session():
    with Session(engine) as session:
        yield session
