""""
CORS Handling - (Cross-Origin Resource Sharing)
Ye browser security mechanism hai jo decide karta hai ki ek origin (frontend) doosre origin (backend) ko access kar sakta hai ya nahi.

Example:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
Dono ke ports different hain, isliye ye different origins hain.

-> We lean how we can connect frontend with backend 

FastAPI mein CORS kaise handle karein?
CORSMiddleware use karte hain.
: code 
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

: end

Parameters ka kaam

Parameter	 |     Meaning

allow_origins	- Kaunse frontend URLs allowed hain
allow_credentials	- Cookies/auth credentials allow karna
allow_methods	- GET, POST, PUT, DELETE etc.
allow_headers -	Kaunse request headers allowed hain


--------------------------------------------------------------------

-> Execution order
Step 1: Start FastAPI first (Terminal 1)
uv run uvicorn backend.main:app --reload

Step 2: Start Streamlit (Terminal 2)
uv run streamlit run frontend/app.py

"""