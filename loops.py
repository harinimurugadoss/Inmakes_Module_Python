'''
In Python, a loop is a fundamental construct that allows you to repeat a block of code multiple times. Let's explore the two main types of loops in Python:
                                                    
1. While Loop: 
   -A while loop repeatedly executes a block of statements as long as a given condition remains true. 
   -The loop continues until the condition becomes false.

2. For Loop: 
   -A for loop is used for iterating over a sequence (such as a list, tuple, dictionary, set, or string). 
   -It works like an iterator method found in other object-oriented programming languages.

Remember, loops are powerful tools for automating repetitive tasks and handling data efficiently in Python!
'''

#while loop

count = 0 #this is my variable
while count < 3: #here we telling to count the number of iterations
    count += 1 #if we use = this is break loop
    # print("Python") # this will print Python 3 times in vertical
    print("Python", end=" ") # this will print Python 3 times in horizontal
'''    
a=10
while count>1:
    count -1 # when we use this -1 we got infinite loop
    print("Python", end=' ')

a=0
while a<5:
    a+=1
    print("welcome")
else:
    print("stop")# this will appear after the while loop is completed
'''

#for loops:
'''
for i in range(0,11): # range(0,11) generates numbers from 0 to 10 (11 is not included), if we asked for 11 numbers (0,11) so its print until 10.
    print(i) # we print numbers from 0 to 10 , why 11 is not included? - because the range function is exclusive of the upper limit
    print(i, end=" ") # if we need in horizontal

for i in range(0,11,2): # here we use 2 as a step, so it will print only 2 mutiples within 0 to 10 , if we give 3 it will print 3 multiples
    print(i, end=" ") # this will print even numbers from 0 to 10 in horizontal
# see the range values its first value is 0 , so we got even numbers

# for odd numbers we can start from 1 e.g. for i in range(1,11,2):
for i in range(1,11,2):
    print(i, end=" ")
'''

#if else elseif in for loop:
# we taking this variable in the list:
a=["apple", "banana", "cherry"]
for fruit in a:
    print(fruit)  # this will print all the fruits in the list.
print("----------------------------------------------") # we printing this for the seperation for list and tuple
# we taking this variable in the tuple:
b=("books", "magazines", "newspapers")
for item in b:
    print(item)  # we need to call the name we assigned for the for loop ,this will print all the items in the tuple.
print("----------------------------------------------") # we printing this for the seperation for tuple and dictionary
# we taking this variable in the string:
c="Hello"
for char in c: # the char name here is to call the for loop function
    print(char, end =' ')  # this will print all the characters in the string.
    #output: Hello
print("----------------------------------------------") # we printing this for the seperation for string and dictionary
#we taking this variable in the dictionary:
d={"name": "Alice", 
   "age": 25, 
   "city": "New York"}
for key in d:
    print(key, ":", d[key])  # this will print all the key-value pairs in the dictionary.