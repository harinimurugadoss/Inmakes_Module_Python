def add(x, y):
    return x + y
print(add(5, 3))    

def subtract(x, y):
    return x - y
print(subtract(5, 3))

def multiply(x, y):
    return x * y
print(multiply(5, 3))

def divide(x, y):
    if y == 0:
        return "error"
    else:
        return x / y
print(divide(5, 3))
