#property decorator:-
'''class user:
    def __init__(self,name,age): #using first paramater(self) we can acess n number of parameter using next
        self.name=name
        self.age=age
#without giving extra paramter we giving variable to use in program
        #self.msg=self.name + ' is ' + str(self.age) + ' years old '
#the above is concordination method this for connecting string, integer using + operator
    def msg(self):
        return self.name + ' is ' + str(self.age) + ' years old '
obj=user('sachin',24)
print(obj.name)#output is sachin
print(obj.age)#output is 24
#print(obj.msg)#output is sachin is 24 years old
#after u think that u need to modify or update something
obj.age=25
print(obj.age)
print(obj.msg()) # after changing this the output is sachin is 25 years old
#print(obj.msg)-but msg is not updated its show old msg so we need to change that msg to function.
'''
# so its hard to change all the class to function a huge program so using decorator is a good option
class user:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    @property #using this we can change the function to property
    def msg(self):
        return self.name + ' is ' + str(self.age) + ' years old '
    
obj=user('sachin',24)
print(obj.name)#output is sachin
print(obj.age)#output is 24
print(obj.msg) #the output is sachin is 24 years old
obj.age=25
obj.name='tendulkar'
print(obj.age) #after changing this the output is 25
print(obj.name) #after changing this the output is tendulkar
print(obj.msg) #after changing this the output is tendulkar is 25 years old