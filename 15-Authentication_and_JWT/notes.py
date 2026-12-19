"""
--------------------
Authentication - 
User ko Verify krna , User ko kitna kiska Access dena hai 

---------------------
JWT (Json Web Token ) - 
Ye token login hone ki baad milta hai , is token m user ki info hote hai.

--------------------
JWT (JSON Web Token) mein 3 parts hote hain: - 
request ki baad response m milta hai hai iske ander 3 chij hote hai 
1. Header    = Ye batata hai ki token ka type kya hai , Algorithm batata hai
2. Payload   = User data rakhta hai
3. Signature = 	Ye verify karta hai ki token genuine hai ya nahi.

---------------------
We need to install the jwt lib - " pip install python-jose "

--------------------
Jose - (Javascript Object Signing and Encryption)

python-jose Python ki ek library hai jo JWT tokens ko:
1. Create karne mein help karti hai.
2. Encode karne mein help karti hai.
3. Decode karne mein help karti hai.
4. Verify karne mein help karti hai.


-------------------------------
time_delta - 
timedelta Python ke datetime module ka part hai. Iska use time mein duration add ya subtract karne ke liye hota hai.

// code start
from datetime import datetime, timedelta
current_time = datetime.now()
expire_time = current_time + timedelta(minutes=30)
print(expire_time)

end code //

timedelta mein kya de sakte ho?
timedelta(days=1,hours=2,minutes=30,seconds=10)


JWT mein use:
expire = datetime.now() + timedelta(minutes=30)

Matlab JWT token 30 minutes baad expire ho
"""