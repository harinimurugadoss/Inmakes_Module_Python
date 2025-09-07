#Data Abstraction:
'''
  - The Hidden function btw to thing which hides and shows only the output is called data abstraction.
  - It helps in reducing programming complexity and effort.
  - while using this we needs to install packages like abc - abstract base class
'''
from abc import ABC, abstractmethod

class TV(ABC):
    @abstractmethod #by using this we can change program as abstractmethod
    def turn_on(self):
        pass #this will pass output like none
    
class SmartTV():
    def turn_on(self):
        print("Smart TV is now ON")

class LEDTV(): #subclass
    def turn_on(self):
        print("LED TV is now ON")

def operate_tv(tv: TV):
    tv.turn_on() #common function here is turn_on

obj1=SmartTV()
obj2=LEDTV()

'''print(obj1.turn_on())
print(obj2.turn_on())''' #this method show the function we pass in output like none so

operate_tv(obj1) #with new fun
operate_tv(obj2)