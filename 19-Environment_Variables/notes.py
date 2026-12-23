"""
Environment Variables kya hote hain?
Environment variables aisi values hoti hain jo hum code ke bahar store karte hain, taaki sensitive information ya configuration code mein hardcode na karni pade.

Example: API keys, database URL, JWT secret key.

1. .env file banao
GROQ_API_KEY=your_secret_key
DATABASE_URL=sqlite:///./test.db
SECRET_KEY=mysecret123


2. Install
uv add python-dotenv


3. Python mein access karo
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

print(api_key)


4. Important difference
Function	     Work
load_dotenv()	.env file load karta hai
os.getenv()	     Variable ki value read karta hai
os.environ	     Environment variables access karta hai
---------------------------------------------------------------

-> os.getenv() ka syntax:
os.getenv("VARIABLE_NAME", "DEFAULT_VALUE")

----------------------------------------------------------------

Yes. Multiple environment variables manage karne ke liye config.py use karna better approach hai.

Recommended structure:
project/
│
├── backend/
│   ├── main.py
│   └── config.py
│
├── .env
└── .gitignore


1. .env
ORIGINS=http://localhost:8501
SECRET_KEY=mysecret
DATABASE_URL=sqlite:///./test.db


2. config.py
import os
from dotenv import load_dotenv

load_dotenv()

ORIGINS = os.getenv("ORIGINS", "").split(",")
SECRET_KEY = os.getenv("SECRET_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")


3. main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.config import ORIGINS

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


Why config.py?
- All configurations in one place.
- main.py clean rahega.
- Multiple files mein configuration reuse kar sakte ho.
- Environment variables manage karna easy hoga.

"""