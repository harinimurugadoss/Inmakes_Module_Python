#set:- it is a collection of unique items that is unordered and unindexed. Sets are written with curly brackets {}.
'''
myset={"apple","banana","cherry",}
print(myset) # this will print the entire set
print(type(myset)) # this will print the type of myset, which is <class 'set'>
'''
#sometimes we got output as banana, apple, cherry and sometimes apple, banana, cherry becz as we already told sets are unordered
'''
myset={"apple","banana","cherry",}
myset1={1,2,3,4,5}
myset2={True, False}
print(myset) # this will print the entire set
print(myset1) 
print(myset2)
'''
# see the outputs are {'cherry', 'banana', 'apple'}
#{1, 2, 3, 4, 5}
#{False, True} - here the alphabetic are unordered and numeric are ordered becz its a whole number

'''
myset={"apple","banana","cherry",1,2,3,4,5,True,False}
print(myset)
'''
# the output will be a set with mixed data types like strings, integers, and booleans but we can get only one either true or false becz we have 1 and true both are considered as true so duplicate values are not allowed in a set we get only one them in the output
# output is {'cherry', 1, 2, 3, 4, 5, False, 'apple', 'banana'}
#if we add 0 in set, we have 0,1,True,False so these will be considered as binary values so we either get 1,0 or true,flase.

#length
'''
print(len(myset)) # this will print the number of items in myset
'''
# the output will be 9 as we have 10 items in the set as we know becz duplicate values are not allowed in a set either 1 or True
# using if function
'''
if 1 in myset:
    print("1 is present in the set")
else:
    print("1 is not present in the set")
'''

#adding elements
'''
myset={"apple","banana","cherry"}
myset.add("orange")
print(myset)
'''
#output is {'cherry', 'banana', 'apple', 'orange'} - unordered

#we storing multiple values in a single variable how to update it using update() method
'''
myset={"apple","banana","cherry"}
myset_1={"orange","grape"} # we use like this becz we can't add multiple elements directly
myset.update(myset_1) # we can add multiple elements using update() method
print(myset)
'''
# output will be {'cherry', 'banana', 'apple', 'orange', 'grape'} - unordered

#removing elements
myset={"apple","banana","cherry"}
myset.remove("banana")
print(myset)

# the output will be {'cherry', 'apple'}

#discarding elements

myset.discard("apple")
print(myset)

# the output will be {'cherry'} - both remove and discard methods can be used to remove elements

#union and intersection
'''
myset={"apple","banana","cherry"}
myset_1={"orange","grape","cherry"}
#z=myset.union(myset_1) # this will combine both sets - this is for union
#print(z) # the output will be {'cherry', 'banana', 'apple', 'orange', 'grape'} - unordered
z=myset.intersection(myset_1) # this will return the common elements in both sets - this is for intersection
print(z) # the output will be {'cherry'} - unordered, as we have only one common element in both sets
'''

#pop function - this used when we call this function it will randomly remove an element from the set

myset={"apple","banana","cherry"}
myset.pop() # if we try to pop(banana) like this myset.pop("banana") it will give an error - its used to remove random elements
print(myset) # this will print the entire set after removing an element


#clear function - this will remove all the elements from the set
'''
myset={"apple","banana","cherry"}
myset.clear()
print(myset) # this will print an empty set
'''
#Frozen set - this will freeze the set, making it immutable
myset=frozenset({"apple","banana","cherry"})
print(myset) # this will print the frozen set
#the output will be frozenset({'cherry', 'banana', 'apple'}) becz it is frozen so we can't change it