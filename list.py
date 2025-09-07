#list:- A list is a collection of items in a particular order. Lists are mutable, meaning you can change their content without changing their identity.
'''
mylist = ["apple", "banana", "cherry"] # in list we need to enclose items in square brackets []
print(mylist) # this will print the entire list
print(type(mylist)) # this will print the type of mylist, which is <class 'list'>

mylist1 = [1,2,3,4,5]
mylist2 = [True, False]
print(mylist1) # this will print the entire list
print(mylist2) # this will print the entire list
'''

'''
#like this how to store all this in a single variable
my_list = ["apple", "banana", "cherry", 1, 2, 3, 4, 5, True, False]
print(my_list) # this will print the entire list
#in list this allow ordered, changable , duplicate . above we did ordered.
'''

#append function - we can add items to the end of the list using append function
fruits = ["apple", "banana", "cherry"]
'''fruits.append("orange") # this will add "orange" to the end of the list
print(fruits) '''# this will print the entire list
#here the output will be ['apple', 'banana', 'cherry', 'orange']

#now how to copy this functions:
mylist = fruits.copy() # this will create a copy of the fruits list
print(mylist) # this will print the entire copied list
#here the output will be ['apple', 'banana', 'cherry', 'orange']

#count method - we can count how many times an item appears in the list
'''fruits = ["apple", "banana", "cherry", "banana", "banana"]
mylist1 = fruits.count("banana")
print(mylist1)'''  # this will print the count of "banana" in the list
#the output will be 3 and see here as we told duplicate values are allowed in list

#extend method - we can add multiple items to the end of the list using extend method
fruits = ["apple", "banana", "cherry"]
car = ["audi", "bmw", "mercedes"]
fruits.extend(car)  # this will add all items from car list to fruits list , we can do the viseversa 
print(fruits) # this will print the entire list , while printing we need to call the fruits list becz we are adding car list to fruits list

#index function - we can find the index of an item in the list , like we have fruit list uh there we need to find the index of cherry means the output will be 2
'''x=fruits.index("cherry")
y=car.index("bmw")
print(x) #output will be 2
print(y)''' #output will be 1

#pop method - we can remove an item from the list using pop method, eg. we need to remove cherry means the output will be ['apple', 'banana'] using this method
'''fruits = ["apple", "banana", "cherry"]
fruits.pop(1) # this will remove "banana" from the list
print(fruits) # this will print the entire list after removing "banana"
car = ["audi", "bmw", "mercedes"]
car.pop(2) # this will remove "mercedes" from the list
print(car)''' # this will print the entire list after removing "mercedes"

#insert method - we can insert an item at a specific index in the list
'''fruits = ["apple", "banana", "cherry"]
car = ["audi", "bmw", "mercedes"]
car.insert(1, "porsche") # this will insert "porsche" at index 1
print(car)''' # this will print the entire list after inserting "porsche"

#remove method - we can remove an item from the list using remove method
'''car = ["audi", "bmw", "mercedes"]
car.insert(1, "porsche") # this will insert "porsche" at index 1
car.remove("bmw") # this will remove "bmw" from the list
print(car)''' # this will print the entire list after removing "bmw"

#ascending order - using .sort()
'''fruits = ["apple", "mango","banana", "guava", "cherry"]
fruits.sort()  # this will sort the list in ascending order
print(fruits)  # this will print the entire list in ascending order
#output will be ['apple', 'banana', 'cherry', 'guava', 'mango']
'''
#descending order - using .sort(reverse=True)
'''fruits.sort(reverse=True)  # this will sort the list in descending order
print(fruits)  # this will print the entire list in descending order
#output will be ['mango', 'guava', 'cherry', 'banana', 'apple']
'''
#reverse order - using .reverse() - this is called build-in method
'''fruits.reverse()  # this will reverse the order of the list
print(fruits)  # this will print the entire list in reverse order
#output will be ['mango', 'guava', 'cherry', 'banana', 'apple']
'''
#clear the list
'''fruits.clear()  # this will remove all items from the list
print(fruits)  # this will print the entire list after clearing
'''