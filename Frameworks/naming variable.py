# simply what python react when we use same variable name in local and global scope
x=100
def naming_variable():
    x=200
    print(x) # it will print local variable value
naming_variable()
print(x) # it will print global variable value