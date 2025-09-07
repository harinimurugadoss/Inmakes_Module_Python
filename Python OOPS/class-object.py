#OOPS:
'''
  - In python, oops is a programming paradigm that uses object and classes in programming.
  - It aims to implement real-world entities like inheritance, hiding, polymorphism,
    encapsulation, etc., in programming.
  - The main concept of OOP is to bind the data and the functions that work on that 
    together as a single unit so that no other part of the code can access this data.
  - Concept of OOP:
    - Class: *A class is a tool, like a blueprint or a template, for creating objects.
             *In python, we use classes to create objects
             *It allows us to bundle data and functionality together.
             *Since everything is an object, to create anything in python we need classes.
    - Object: *Object are an encapsulation of variables and functions into a single entity.
              *Objects get their variables and functions from classes.
              *Classes are essentially templates for creating objects.
    - Polymorphism: The ability to present the same interface for different data types.
    - Encapsulation: The bundling of data and methods that operate on that data within one unit.
    - Inheritance: The mechanism of acquiring the properties and behaviors of a parent class by a child class.
    - Data Abstraction: The concept of hiding the complex implementation details and showing only the essential features of the object.
'''

'''
class Dog:
    def __init__(self,name,age):
        self.name= name
        self.age= age

    def color(self):
        print(f"{self.name}")
        
obj=Dog(name="Buddy",age=5)
obj.color()
print(f"{obj.name} is golden color")
print(f"{obj.age} years old")


class car():  
#pass # until this we just called so we don't get any output
#object=car() # created an object
    a=10
    print(type(a)) # int
object=car()
print(type(object)) # <class '__main__.car'>
'''
#class attributes: - the variable created inside a class is called class attributes
'''
class student():
    name="John"
    age=21
    course="Computer Science" #here we given those name,ages,courses are called class attributes

#get attributes - by this without object we can call and print the output
print(getattr(student,"name")) #John
print(getattr(student, "age")) #21
print(getattr(student, "course")) #Computer Science
#we also add the data which is not present in the class
print(getattr(student, "gender", "Male")) #we get output as male becz we entered the data after the variable, this is a trick to avoid errors

#but, we need to create a gender data ryt how we can add that is using set attribute
#Set Attribute - too add data newly
setattr(student, "gender", "Male") #now we told to set the gender as Male
#print(getattr(student, "gender")) # we will get output as Male

# dot notation:
print(student.gender) # just needs to call the attribute directly
print(student.name) #john
#from his how we create or get or to set the value
student.city = "Chennai"
print(student.city) #Chennai
#we done all this is called mapping proxy attribute is stored as dictionary
#to check it
print(student.__dict__) #{'name': 'John', 'age': 21, 'course': 'Computer Science', 'gender': 'Male', 'city': 'Chennai'}
'''
#Instance Attributes:
'''
    - Instance attributes are variables that are unique to each object (instance) of a class.
    - They are usually defined inside the __init__ method using self, but they can also be added to an object later.
        *They belong to the object, not the class.
        *Each instance (object) of the class can have different values for its attributes.
        *They are accessed using object_name.attribute_name.
        *Example: self.name, self.age in a class.
'''
# we taken this from the class
'''
class user:
    course="computer science"
object=user()
print(user.course) #computer science

# now we taken this from the object
print(object.course) #computer science
#just checking in dictionary for class & object
print(user.__dict__) #output: {'__module__': '__main__', 'course': 'computer science', '__dict__': <attribute '__dict__' of 'user' objects>, '__weakref__': <attribute '__weakref__' of 'user' objects>, '__doc__': None}
print(object.__dict__) #output: {}
'''
#so there is no dict for object to create this we need to add instance attributes

#class method:
''' - by own
class student:
    name="John"
    age=21
    course="Computer Science"

    @classmethod
    def get_details(cls):
        return f"Name: {cls.name}, Age: {cls.age}, Course: {cls.course}"

print(student.get_details())
'''
'''class student:
    name="John"
    age=21
    
    def printall():
        print("Name:", student.name)
        print("Age:", student.age)
student.printall() #Name: John,Age: 21
print(student.__dict__)'''
# we directly called here using class name

#instance method:-
'''class student:
    name="John"
    age=21

    def printall(self): # this is called object instance method, here we can pass the object and can give n numbers of parameters
        print("Name:", student.name)
        print("Age:", student.age)
#we created an instance method
obj=student() # created an object , rember we can't run using attribute name
obj.printall() #Name: John, Age: 21
#by using class name
student.printall(obj) #Name: John, Age: 21'''

#__init__ method(class constructor): - we create a object then initialize from that attributes we run the object
'''class student:
    def __init__(self): #wht this do means its directly push the progrm to object and we get output
        print("Kamali")
obj=student() #Kamali

#now we gonna do using parameters:
class student:
    def __init__(self, name, age):# we can pass n number of parameters here
        self.name = name
        self.age = age
obj=student(name="John", age=21)
print(obj.name) #John
print(obj.age) #21'''

#Static Method: - need to call separately
'''class student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def printall(self):
        print(self.name,self.age)
    @staticmethod  # using this we call all functions, obj 
    def welcome():
        print("Welcome to the student portal")
        
obj=student(name="John", age=21)
obj.printall()
student.welcome()
#output: John 21, Welcome to the student portal'''