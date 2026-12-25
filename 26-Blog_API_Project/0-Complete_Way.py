""""
------------ Blog API Project -------------
1) MySQL Setup & FastAPI Start 
2) CRUD APIs
3) JWT Auth
4) Pagination + Search 
5) Code Push to Github

----------------------------------------------------------------------------
FastAPI
   ↓
SQLAlchemy
   ↓
MySQL / SQLite / PostgreSQL
   ↓
Data Store


- MySQL, SQLite, PostgreSQL → Ye teeno Database Management Systems (DBMS) hain.

- SQLAlchemy → Python ORM hai, jisse tum Python code ke through in databases se interact kar sakte ho.

- FastAPI → API banane ke liye use hota hai.
------------------------------------------------------------------------------

-> Create a DB in mysql or install sqlalchemy , pymysql (Python driver jo MySQL se connection banata hai.)

-> How to get URL of That DB 
Format:
DATABASE_URL ="mysql+pymysql://username:password@localhost:3306/database_name"


Example:
DATABASE_URL = "mysql+pymysql://root:1234@localhost:3306/mydb"


Breakdown:
- root = MySQL username
- 1234 = MySQL password
- localhost = Host
- 3306 = Default MySQL port
- mydb = Database name


"""