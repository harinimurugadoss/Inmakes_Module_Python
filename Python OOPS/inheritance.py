#Inheritance:
'''
  - Inheritance allow us to define a class that inherits
    all the methods and properties of another class.
  - The class that is inherited from is called the parent class (or base class),
  - The class that inherits from another class is called the child class (or derived class).
  - Types:
    * Single Inheritance - from one parent class to one child class.
    * Multiple Inheritance - from multiple parent classes to one child class.
    * Multilevel Inheritance - from one parent class to a child class, and then from the child class to another class.
    * Hierarchical Inheritance - from one parent class to multiple child classes.
    * Hybrid Inheritance - a combination of two or more types of inheritance.
'''
#single inheritance
'''class A:
    def speak(self):
        print("Animal speaks")

class B(A): #this is single inheritance
    def bark(self):
        print("Dog barks")

dog = B() #dog here is object of B class
dog.speak()  # Inherited method , output: Animal speaks
dog.bark() #output: Dog barks'''

#Multiple Inheritance
'''class A:
    def method1(self):
        print("method from class A")

class B:
    def method2(self):
        print("method from class B")

class C(A, B): #this is multiple inheritance
    def method3(self):
        print("method from class C")

cat = C() #cat here is object of C class
cat.method1()  # Inherited method , output: method from class A
cat.method2()   # Inherited method , output: method from class B
cat.method3()   # Output: method from class C
#remember to run the last class because if we run others we got error.
'''
#Multilevel Inheritance
'''class A:
    def method1(self):
        print("method from class A")

class B(A):
    def method2(self):
        print("method from class B")

class C(B):
    def method3(self):
        print("method from class C")

dog = C() #dog here is object of C class
dog.method1()  # Inherited method , output: method from class A
dog.method2()   # Inherited method , output: method from class B
dog.method3()   # Output: method from class C
'''
#Hierarchical Inheritance
'''class A:
    def draw(self):
        print("Drawing Shape")

class B(A):
    def circle(self):
        print("Round Shape")

class C(A):
    def rectangle(self):
        print("Rectangle Shape")

obj=B()
obj.draw()
obj.circle()

obj=C()
obj.draw()
obj.rectangle()
'''
#output:
'''Drawing Shape
Round Shape
Drawing Shape
Rectangle Shape'''

#Hybrid Inheritance
class Grand_Parent:
    def gen1(self):
        print('Generation 1')

class Parent(Grand_Parent):
    def gen2(self):
        print('Generation 2')

class Father(Grand_Parent):
    def gen3(self):
        print('Generation 3')

class Grand_son(Parent,Father):
    def gen1(self):
        print('Generation 4')
        
#we gonna call all the function in once
obj=Grand_Parent()
obj.gen1()

obj=Parent()
obj.gen1()
obj.gen2()

obj=Father()
obj.gen1()
obj.gen3()

obj=Grand_son()
obj.gen1()
obj.gen2()
obj.gen3()

#output:
'''
Generation 1
Generation 1
Generation 2
Generation 1
Generation 3
Generation 4
Generation 2
Generation 3
'''