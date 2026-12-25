""""
Rate Limiting ka matlab hai: ek user/API client kitni requests ek fixed time mein bhej sakta hai, uski limit set karna.

Example:

Ek API ki limit hai:
- 10 requests per minute.
- First 10 requests → Allowed.
- 11th request → Blocked (HTTP 429 Too Many Requests).

Using ( "SlowAPI ")
-----------------------------------------------------------------------

Difference:
- Request → FastAPI ka incoming HTTP request object.
- requests → Python library jo HTTP requests send karti hai (requests.get()).

"""