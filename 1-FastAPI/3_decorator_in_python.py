# create a decorator function : means simple function treat as a decorator function.
def fun(f):
  def wrapper(*args, **kwargs):
    print("Before the Addition function")
    res = f(*args, **kwargs)
    print("After the Addition function")
    return res

  return wrapper


@fun
def add(a=5, b=10):
  print(a + b)
  return a + b


result = add(2, 5)

"""
Samjho ki ab hoga kya , 1st we will create a function or use them as a decorator , called is -> fun(f).
2nd we will create decorator of that function and write a function after that means -> add(a=5,b=10) right.

Now -> add function as a argument @fun is function m jayega , or fun(f) or fun function take a f as a arguments means that f is add() function.

"""