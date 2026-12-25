x = 10

def show():
    print(x)  # No global needed

def update():
    global x
    x = 20    # global needed

show()   # output 10
print(x) # output 10

# ------ But if you define it globally and then you chnage it then it affact globally means
update()  # Output - 10
print(x)  # Output - 20