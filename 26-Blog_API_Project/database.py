""""
Isme hum:
- MySQL se connection banayenge (engine).
- Database sessions create karenge (SessionLocal).
- Base class define karenge.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base , sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL=os.getenv("DATABASE_URL")

# MySQL database se connection
if DATABASE_URL is None:
  raise ValueError("DATABASE_URL not found")

engine=create_engine(DATABASE_URL)

SessionLocal=sessionmaker(bind=engine)

Base=declarative_base()




