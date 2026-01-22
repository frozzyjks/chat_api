from sqlmodel import create_engine
from tenacity import retry, stop_after_attempt, wait_fixed

DATABASE_URL = "postgresql://postgres:postgres@db:5432/postgres"

@retry(stop=stop_after_attempt(10), wait=wait_fixed(2))
def get_engine():
    return create_engine(DATABASE_URL, echo=True)
