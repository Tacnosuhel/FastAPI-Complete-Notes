# Phase 1 -  Problem 
# def add(a,b):
#   return a+b

# result=add("Suhel",10)
# print(result)

# ---------------------
# Phase 2 - Solution 
# def add(a:int,b:int):
#   return a+b


# if you put any other data type , then vscode show error
# result=add(2.5,10)
# print(result)

# ------------ Type Hint in list , tuples , dictionary 

from typing import Any

# list 
digits:list[int]=[1,2,3,4,5]
print(digits)
# store any dtype 
all_digits:list[Any]=[1,2,3,"Suhel",2.5]
print(all_digits)


# tuples - fixed with there dtype position 
number:tuple[int]=(5,)
print(number)

# with multiple values with diff dtype
study:tuple[int,str,float]=(1,"Suhel",85)
print(study)


# Dict -> dict[key_type, value_type]
prices: dict[str, float] = {"apple": 120.5, "banana": 60.0}
print(prices)
