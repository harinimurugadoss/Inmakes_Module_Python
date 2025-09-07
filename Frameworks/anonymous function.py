# Anonymous function
'''
   There is a n number of arguments but in result we got in sinlge expression,
   its called as anonymous function.What we have in anonymous function:
   -Lambda function
   -Map function
   -Filter function
   -Reduce function
'''
#Lambda function
'''
   *Lambda function is a small anonymous function.
   *Lambda function can take any number of arguments, but can only have one expression.
   *The expression is evaluated and returned.
   *Lambda functions are syntactically restricted to a single expression.
   *They are used when you need a nameless function for a short period of time.

x = lambda b:2+b
print(x(3)) # the argument is b ryt so we need to pass the value of b iside the brackets
#the output will be 5

#for multiple arguments
x = lambda a, b, c:a*b/c
print(x(8, 10, 34)) # the output will be 2.3529411764705883

#using lambda in functions:
def my_fun():
    return lambda a, b:a*b
my_result = my_fun()
print(my_result(5, 6)) # the output will be 30
'''

#Map function
'''
   *The map() function executes a specified function for each item in an iterable (like a list).
   The item is sent to the function as a parameter.

   Syntax: map(function, iterable)
   
   *function-Required, the function to execute for each item
   *iterable-Required, a sequence, collection, or iterator to process.
   You can send many iterables as you like, just make sure the function has
   one parameter for each iterable.

def fn(n):
    return len(n)
x=map(fn, ('car', 'bike', 'cycle'))
print(x)
print(type(x))
print(list(x))
# we did to count using len function
'''

#filter function
'''
   *The filter() function filters a sequence (like a list) and returns a new list containing
   only the elements that satisfy a certain condition.
   *It uses a function that tests each element in the sequence to determine if it should be included
   in the new list.

   Syntax: filter(function, iterable)

   *function-Required, a function that tests whether each element of an iterable is true or false
   *iterable-Required, a sequence, collection, or iterator to filter

numbers=[1, 5, 8, 7, 12, 22]
def fn(x):
    if x+1<8:
        return False
    else:
        return True
    
a=filter(fn,numbers)
for x in a:
    print(x)
#output will be 8, 12, 22
'''

#reduce function:
'''
In Python, the functools module provides a reduce function that is used for aggregating the items of a sequence using a specified
function to produce a single The reduce function successively applies the specified binary function to the items of the sequence, reducing them to a single accumulated result.
function: A binary function that takes two arguments and is applied cumulatively to the items of sequence.

sequence: A sequence (e.g., list, tuple) of values that will be reduced.
initial (optional): An optional initial value. If provided, it will be used as the first argument to the function on the first call.
'''
from functools import reduce
def multiply(x, y):
    return x * y
result=reduce(multiply,[2,3,5,6,7])
print(result)

#output will be 1260