""""
SQLAlchemy ek Python library hai jo Python code ke through database create aur manage karne mein help karti hai.

Isme hume manually SQL queries likhne ki zarurat kam padti hai. Hum Python classes se database tables bana sakte hain.

1. Installation
pip install sqlalchemy


2. Database create karne ka code
--------------------------------
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base

# 1. Database connection
engine = create_engine("sqlite:///mydb.db")

# 2. Base class
Base = declarative_base()

# 3. Table Model
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    age = Column(Integer)

# 4. Create table
Base.metadata.create_all(bind=engine)
-----------------------------------


3. Ab ek-ek keyword samjho
1. create_engine()
engine = create_engine("sqlite:///mydb.db")

- Database se connection establish karne ke liye.
- mydb.db database file ka naam hai.
- File nahi hai toh automatically create ho jayegi.

2. declarative_base()
Base = declarative_base()

- Ek base class create karta hai.
- Iske through hum apne database models banate hain.

3. class User(Base)
class User(Base):

- Python class ko database model banata hai.
- Ye class database ki table represent karegi.

4. __tablename__
__tablename__ = "users"

- Database mein table ka naam define karta hai.

5. Column()
id = Column(Integer, primary_key=True)
name = Column(String)
age = Column(Integer)

- Table ke columns define karta hai.
- Integer = Integer data
- String = Text data
- primary_key=True = Unique primary key.

6. Base.metadata.create_all()
Base.metadata.create_all(bind=engine)

- Defined models ki tables database mein create karta hai.
- Table already exist karti hai toh dobara create nahi karta.

4. Database ka final structure
mydb.db
users

id	name	age
1	Rahul	22
2	Aman	24

Example structure. Abhi code sirf table create karega, data insert nahi karega.
Abhi bas ye 6 cheezein samjho:
- create_engine → Database connection
- declarative_base → Base class
- class User(Base) → Model
- __tablename__ → Table name
- Column → Table columns
- create_all → Table create karna

--- >
Model = Python class

Table = Actual database structure

-----------------------------------------------------------------

1. sessionmaker kya hai?
sessionmaker ek factory hai jo database sessions create karta hai.
-- code 
SessionLocal = sessionmaker(bind=engine)

-- comments
- sessionmaker() → Session banane ka setup karta hai.
- SessionLocal → Session create karne wali factory hai.


2. Session kya hai?
Session database ke saath actual operations manage karne ke liye use hota hai.

Jaise:
- Data insert
- Data read
- Data update
- Data delete
- Commit changes
3. Dono ko saath samjho
SessionLocal = sessionmaker(bind=engine)
db = SessionLocal()



Yahan:
- sessionmaker → Session banane ki factory.
- SessionLocal → Factory ka naam.
- SessionLocal() → Actual database session create karta hai.
- db → Created session object.
"""