#tuple - A tuple is a collection of items that is ordered and unchangeable. Tuples are written with round brackets () - parentheses
'''
mytuple = ("fruits", "vegetables", "cooldrinks")
print(mytuple) # this will print the entire tuple
print(type(mytuple)) # this will print the type of mytuple, which is <class 'tuple'>

mytuple1 = (1, 2, 3, 4, 5)
mytuple2 = (True, False)
print(mytuple1) # this will print the entire tuple
print(mytuple2) # this will print the entire tuple
'''
#storing mutiple items in a tuple
'''
mytuple = ("fruits", "vegetables", "cooldrinks","cars", "bikes",1,2,3,4,5,True,False)
mytuple_1 = ("cars", "bikes")
mytuple_2 = (True, False)
mytuple_3 = (1, 2, 3, 4, 5)
'''

'''
print(mytuple_1) # this will print the entire tuple
print(mytuple_2) # this will print the entire tuple
print(mytuple_3) # this will print the entire tuple
'''
#output for all the tuples will be:
#('fruits', 'vegetables', 'cooldrinks')
#('cars', 'bikes')
#(True, False)
#(1, 2, 3, 4, 5)

#len- to count the number of items in a tuple
'''
mytuple = ("fruits", "vegetables", "cooldrinks","cars", "bikes",1,2,3,4,5,True,False)
print(len(mytuple)) # this will print the number of items in mytuple
#the output will be 12
'''
#we can also use parentheses in string when we call this without comma this will assume it as a string so in tuple we need to add a comma
'''
a = ("apple")
print(a) # this will print the string "apple"
print(type(a)) # this will print the type of a, which is <class 'str'>

a=("apple",)
print(a) # this will print the tuple ('apple',)
print(type(a)) # this will print the type of a, which is <class 'tuple'>
'''

#in tuple we can access items using indexing
a=("apple","banana","cherry")
print(a[0]) # this will print the first item in a
print(a[1]) # this will print the second item in a
print(a[2]) # this will print the third item in a
#the output will be: apple,banana,cherry

#we need to reverse the tuple
a = a[::-1]
print(a) # this will print the reversed tuple ('cherry', 'banana', 'apple')

if "apple" in a:
    print("Apple is present in the tuple")
else:
    print("Apple is not present in the tuple") # we can use if else condition in tuple

# as we already told we can't add or change the items in a tuple but using list we can
b=list(a) # converting tuple to list
#now we changed the tuple to list now using the list function we can add, remove or change items
b.append("orange") # this will add "orange" to the end of the list
print(b) # this will print the entire list after adding "orange"