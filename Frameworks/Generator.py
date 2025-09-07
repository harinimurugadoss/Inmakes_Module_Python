# Generator
'''
the generator is used in python as a way to create iterators in a more concise and readable manner
in a simple example, a generator can be created using a function with the yield statement
in simple form to tell means, it allows you to pause the function and return an intermediate result
'''
def demo():
    return 5
a=demo()
print(a) # this is normal form

# using yield for generator function
def demo():
    yield 5
a=demo()
print(a) # in this concept we get an id - output:-<generator object demo at 0x000002B5A82A5BC0>

# as we get id after running yield means we need to iterate to get the value , how? the vaiable we called in function we need to add .__next__() with it 
def demo():
    yield 5
a=demo()
print(a.__next__) # this will print <method-wrapper '__next__' of generator object at 0x0000021C745E5C70> 

# so we all need is just to print a what we can dod means
def demo():
    yield 5
a=demo()
print(a.__next__()) # this will print 5
