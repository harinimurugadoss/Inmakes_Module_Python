from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Lion(Animal):
    def sound(self):
        return "Lion will Roar!"

class Tiger(Animal):
    def sound(self):
        return "Tiger will Growl!"

lion = Lion()
tiger = Tiger()

print(lion.sound())
print(tiger.sound())
