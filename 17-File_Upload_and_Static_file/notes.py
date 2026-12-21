"""
-> Isme hum file ko Upload & img display krenge with the help of backend

-----------------------------------------------------------------------------

-> StaticFiles
* FastAPI mein StaticFiles ka use static files serve karne ke liye hota hai.
* Static files = jo files change nahi hoti dynamically.
Examples:
- CSS files
- JavaScript files
- Images (PNG, JPG)
- HTML files

----------------------------------------------------------------------

-> shutil
* Python mein shutil ek built-in module hai jo files aur folders ko manage karne ke kaam aata hai.
* Yaad rakho: shutil = High-level file and folder operations.

-------------------------------------------------------------------------

-> public path
FastAPI mein public path ka matlab hota hai aisa URL path jiske through users kisi resource ko access kar sakte hain.

Example:
app.mount("/public", StaticFiles(directory="uploads"), name="public")

Ab agar uploads folder mein image.png hai, toh browser se access kar sakte ho:
http://127.0.0.1:8000/public/image.png


Samjho:
- uploads = Actual folder (server par).
- /public = URL path.
- image.png = File.
Important: /public koi compulsory keyword nahi hai. Tum /static, /files ya koi bhi path rakh sakte ho.

* FastAPI mein mount() ka use kisi application ya directory ko ek specific URL path ke saath attach karne ke liye hota hai.

------------------------------------------------------------------------

-> shutil.copyfileobj()
shutil.copyfileobj() ka use ek file-like object ka content doosre file-like object mein copy karne ke liye hota hai.

Syntax
shutil.copyfileobj(source, destination)



"""