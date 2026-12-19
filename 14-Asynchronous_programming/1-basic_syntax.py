import asyncio

# 1. Normal function
def my_function1():
    return "Hello"

# 2. Async function
async def my_function2():
    return "Hello"

# 3. Async + Await
async def my_function3():
    return "Hello"


async def my_function():
    result = await my_function3()
    return result

"""
Remember:
- async def → Asynchronous function.
- await → Wait for an asynchronous operation to complete.
- await can only be used inside an async function (or another valid async context).
"""