import sqlite3
from fastapi import FastAPI
app=FastAPI()

conn=sqlite3.connect("mydb.db")

cursor=conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Users(
id INTEGER,
name TEXT,
roll_num INTEGER
)
""")

conn.commit()

conn.close()

@app.get("/")
def home():
  return {"Message":"Database Created Succussfully.."}