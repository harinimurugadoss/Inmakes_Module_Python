'''
* A function is a block of code which only runs when it is called.
* You can pass data, known as parameters, into a function.
* A function can return data as a result.   
'''

'''#calling function:
def my_function(): # we using def here for defining a function correctly ,  we need to use parentheses after the function name
    print("Hello from a function") #upto this we created a function but we run this we won't see any output
my_function() #here we called the function and its run .
#output:Hello from a function
# before we need to print something we stops until print but if we using function we need to create the print code in function and after that we need to call it to get output.

#Using parameters
def my_function(name):# the name we using inside the parentheses is a parameter
    print("Python", name) # here we using the parameter in print statement
my_function("is awesome") # here we passing the value to the parameter

def my_function(Course, Tenure):
    print("I am learning", Course, Tenure, "months internship training")
my_function("Python", 3)
'''
# *arg: - this allows us to pass a variable number of arguments to a function
'''def my_function(*kids): # here we using * before the parameter name to make it as a tuple
    print(kids[2]) # its like indexing like which poistion we need means we can call that position
my_function("Emil", "Tobias", "Linus") # output: Linus
# here we passing 3 values but we can pass any number of values
'''

# Arbitrary Keyword Arguments(**kwargs)
'''
* If you do not know how many keyword arguments will be passed to your function, add two asterisks (**) before the parameter name in the function definition.
* This way the function will receive a dictionary of arguments, and can access the items accordingly.

def my_function(**kid):  # here we using ** before the parameter name to make it as a dictionary
    print("His last name is " + kid["lname"])  # we can access the value by using the key
#lname-lastname
my_function(fname="Tobias", lname="Refsnes")  # here we passing the values as key-value pairs
# output: His last name is Refsnes
'''

#default parameter value
'''def my_function(country = "Norway"):
    print("I am from ", country)
my_function()
# in before case we need to call my_function() to see the output but in default parameter case we don't need to call it , its automatically called.
# output: I am from  Norway

def my_function_2(age='24 years old'):
    print("I am " + age)
my_function_2()
# output: I am 24 years old
'''
#passing a list arguments:
'''
def my_function_3(food):
    for x in food: # i given as x so we need to call x in print
        print(x)
fruits = ["apple", "banana", "cherry"] # doing list becz iit is list argument
my_function_3(fruits)
#output: apple
         banana
         cherry
'''

#return statement:
'''def my_function(x):
    return 5 * x # also we added condition here , we can you return with arithmetic operations most of the time
print(my_function(3)) # called function in brackets we using 3 instand of x
# so the output will be 15
'''

#pass statement:
'''def my_function():
    pass # this function does nothing it's just a placeholder used to skip
# the is no output for this
'''

#Recursions:
'''
* Python also accepts function recursion, which means a function can call itself.
* Recursion is a common mathematical and programming concept. 
* It means that a function calls itself in order to solve a problem.
* This has the benefit of meaning that you can loop through data to reach a result.
* The developer should be very careful with recursion as it can be quite easy to slip into writing
a function which never terminates, or one that uses excess amounts of memory or processor power.
*However, when written correctly recursion can be a very efficient and mathematically-elegant approch to programming.
'''
#factorial
def factorial(a):
    if a == 1:
        return 1
    else:
        return(a*factorial(a-1))
print(factorial(5))