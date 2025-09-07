# using global keyword
x = 100
def global_keyword_example():
    global x  # Use the global keyword to declare that we are using the global variable x
    x = 200  # Now we are creating a global variable
    print("Inside function:", x)
global_keyword_example()
print("Outside function:", x)