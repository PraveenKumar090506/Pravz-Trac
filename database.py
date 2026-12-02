from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
db_url = "postgresql+psycopg://postgres:praveen123@localhost:5432/databasepraveen"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)