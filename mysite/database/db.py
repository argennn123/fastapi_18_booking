from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# DB_URL = 'postgresql://postgres:adminadmin@localhost/fastapi_booking_18'
DB_URL = 'postgresql://postgres:postgres@fast_db/postgres'

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(engine)

Base = declarative_base()