#dictionary-  A data structure that stores key-value pairs
'''
mydict={
    "name": "John",
    "age": 30, # as well as we need to use commas(,) after each key-value pair
    "city": "New York" # we use colon(:) after key name 
} # in tuple,set we give values in curly braces regularly but in dictionary we need to give key name and values for each key
print(mydict)
print(type(mydict)) # this will print the type of the data structure - it will be <class 'dict'>
'''
# the output is { 'name': 'John', 'age': 30, 'city': 'New York' } , and the type is <class 'dict'>

#changable and duplicate
'''mydict={
    "name": "John",
    "age": 30,
    "age": 40, # here we changed the value as 30 to 40 by reassigning the key that consider only the last added duplicate values
    "city": "New York"
}
print(mydict)
print(type(mydict)) 
print(len(mydict)) # this will print the number of key-value pairs in the dictionary - it will be 3 as we have 3 unique keys becz duplicate doesn't count.
'''
#functions
mydict={
    "name": "John",
    "age": 30,
    "city": "New York"
}

print(mydict.keys()) # this will print the keys of the dictionary - output will be dict_keys(['name', 'age', 'city'])
print(mydict.values()) # this will print the values of the dictionary - output will be dict_values(['John', 30, 'New York'])
print(mydict.get("name")) # this will print the value of the key "name" - output will be 'John'
mydict.update({"country": "USA"}) # this will add a new key-value pair to the dictionary
print(mydict) # output will be {'name': 'John', 'age': 30, 'city': 'New York', 'country': 'USA'} - new key-value pair added
mydict.pop("age") # this will remove the key "age" from the dictionary
print(mydict) # output will be {'name': 'John', 'city': 'New York', 'country': 'USA'} - key "age" removed

if "age" in mydict:
    print("Yes")
else:
    print("No") # this will print "No" because "age" is not in the dictionary

#once we did changed or updated the key values its only reflect in the output
