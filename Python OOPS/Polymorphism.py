#Polymorphism:
'''
  - The word polymorphism means having many forms.
  - In programming, polymorphism means the same function name (but different signatures) being used for different types.
  - The key difference is the data types and number of arguments used in function.
  
Method Overloading in Python:-
  * Method overloading is the ability to have multiple methods with the same name but a different number of parameters.
  * Python does not support method overloading unlike other OOP's languages such as java and c++.
  * When we define a method with the same name as an already existing method, Python replaces the add method with the new method
  * Its raises a TypeError when we try to access the old method.
  
Method Overriding in Python:-
  * When we want to change the behavior of a method defined in the parent class, we can simply create a new method in the child class with the same name as the method in the parent Class
  * The new the overrides, the old method. This is called Method Overriding
'''
class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        return "Bark!!"

class Cat(Animal):
    def sound(self):
        return "Meow!!"
    
def animal_sound(animal):
    return animal.sound() #here after animal we using .sound becz common function name here is that 

dog=Dog()
print(Dog.sound(dog))
cat=Cat()
print(Cat.sound(cat))
#This is one method like calling this , other one is 
print('..................................')
dog=Dog()
print(animal_sound(dog))
cat=Cat()
print(animal_sound(cat))