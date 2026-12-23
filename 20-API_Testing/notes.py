"""
-> API Testing 
API testing ka matlab check karna ki API correctly request receive kar rahi hai aur expected response return kar rahi hai ya nahi.

-> Why API Testing 
API Testing isliye karte hain taaki verify kar sakein ki API correctly work kar rahi hai ya nahi.

Main reasons:
1. Correctness: Expected output mil raha hai ya nahi.
2. Error handling: Invalid input par correct error aa raha hai ya nahi.
3. Status codes: 200, 404, 422 etc. correct hain ya nahi.
4. Reliability: Code changes ke baad API break toh nahi hui.

-------------------------------------------------------------------------

1. assert kya hai?
assert condition check karta hai.
- Condition True → Test pass.
- Condition False → Test fail.
Example:
x = 10
assert x == 10  # Pass
assert x == 5   # Fail
Tumhare API test mein:
assert response.status_code == 200
Matlab response status code 200 hona chahiye.


2. test_main.py run kaise hoga?
Haan, project root folder mein run karo:
uv run pytest
Pytest automatically test_*.py files discover karta hai.


3. httpx install nahi kiya?
Install kar lo:
uv add httpx
Kyun? FastAPI ka TestClient internally HTTPX use karta hai.

4. Run test
uv run pytest

---------------------------------------------------------------------

-> take care , test_main file m har function ko " text_ " se start krna compulsary hai 
"""