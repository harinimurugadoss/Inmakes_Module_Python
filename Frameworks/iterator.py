'''
what is iterator? - we commonly use "i" in for loops that is called iterator
from one transformer to another, the iterator allows us to traverse through a collection of elements without exposing the underlying structure.
aslo just in maths we do ryt to get the next element in a sequence

my_list=[1, 2, 3, 4, 5]
for i in my_list:
    print(i)
    
#alternative iterator
my_list=iter(my_list)
print(my_list.__next__)
#here we get the id - <method-wrapper '__next__' of list_iterator object at 0x000001E3A6AADA20> - we confirm that it's an iterator
print(my_list.__next__()) # this will print 1
print(my_list.__next__()) # this will print 2
print(my_list.__next__()) # this will print 3
print(my_list.__next__()) # this will print 4
print(my_list.__next__()) # this will print 5
print(my_list.__next__()) # this will give error as there is no next element - StopIteration
'''
#we use this iteration in all data types
#we use this tuple

my_tuple=("apple", "banana", "cherry")
my_tuple=iter(my_tuple)
print(my_tuple.__next__()) # this will print apple
print(my_tuple.__next__()) # this will print banana
print(my_tuple.__next__()) # this will print cherry