# from typing import Callable
def add(a=5,b=1):
  print(a+b)

x=10

if callable(add):
  add()
else:
  print("That's Not A function")

"""
Python mein built-in callable() function check karta hai ki koi object callable hai ya nahi.

print(callable(add))      # True
print(callable(Student))  # True
print(callable(obj))      # True
print(callable(10))       # False

Important: Har callable function nahi hota, lekin har normal function callable hota hai.

"""