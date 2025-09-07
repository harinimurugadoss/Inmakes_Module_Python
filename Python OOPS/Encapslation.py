#Encapsulation:
'''
In Python, data encapsulation is achieved through the use of private, public, and 
protected attributes.

1. Public attributes:-
  - Public attributes are accessible from outside and inside the class.
  - They can be accessed using the dot notation.

2. Protected attributes:-
  - Protected attributes are denoted by a single underscore ('_').
  - They should be treated as if they were private, but can be accessed in subclasses.
  - Protected attributes are denoted by a single underscore ('_').
  - They should be treated as if they were private, but can be accessed in subclasses.

3. Private attributes:-
  - Private attributes are denoted by a double underscore ('__').
  - They can only be accessed within the class itself, not from outside.
  
It's important to note that Python doesn't enforce strict access control, 
so the conventions for private and protected attributes rely on naming conventions 
rather than strict access restrictions.
  
eg:- if we have a bank means there is a bank manager->bank employee->bank customers.
what manager can access:
- Bank employee's id (protected)
- Bank customer's id (public)
what employees can access:
- Bank employee's id (protected)
'''

#Public Attributes:
'''class pub_class:
    def __init__(self): #we using init becz to access through file after that we calling common parameter self
        self.public='using public'
    #to run this constructor we need to call another def function
    def pub_method(self):
        return'This is a public method'
    
obj=pub_class()
print(obj.public) #accessing public attribute
print(obj.pub_method()) #accessing public method
'''

#Protected Attributes: why using ._ heere means this need not to be public
'''class protected_class:
    def __init__(self):
        self._protected='using protected' #using ._ becz it should be treated as protected 
    def protected_method(self):
        return'This is a protected method'

obj=protected_class()
print(obj._protected) #accessing protected attribute and using same ._ here too
print(obj.protected_method()) #accessing protected method
'''

#Private Attributes: why using .__ heere means this need not to be public
'''class Private_class:
    def __init__(self):
        self.__Private='using protected' #using .__ becz it should be treated as private 
    def private_method(self):
        return'This is a protected method'

obj=Private_class()
print(obj.__Private) #accessing private attribute and using same .__ here too   
print(obj.private_method()) #accessing private method
#attributr error has been shown becz this is private.
'''
# we can't use public while using protected & private.
# we can't use protected while using private.

#Banking concept:
'''class Bank:
    def __init__(self, balance):
        self.balance=balance  #public attribute
        
class Bank:
    def __init__(self,balance):
        self._balance=balance   #protected
        
class Bank:
    def __init__(self,balance):
        self.__balance=balance  #private
  
obj=Bank(1000)
print(obj.balance) #public,ts show the output value as 1000
#print(obj._balance) #protected,its show the output value as 1000
#print(obj.__balance) #private, here attribute error has been shown becz this is private.
'''