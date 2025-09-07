#if else elif
'''
a=int(input("enter your number: "))
b=int(input("enter your number: "))

if a>b:
    print("a is greater than b") #here we given a=10, b=5 the output will be a is greater than b but when we give a=5, b=10 in output we will not get any output becz we only applied if condition 
elif a==b:
    print("a is equal to b") #here we given a=5, b=5 the output will be a is equal to b , it checks the if condition first , if it's false then it checks elif condition, if it's also false then it goes to else condition.
else:
    print("b is greater than a") #so we need to apply else condition to cover all possible cases.
'''
# nested if condition - we can use if condition inside another if condition

x=10
y=-5
if x>0:
    print("x is positive")
    if y>0:
        print("y is also positive")
    else:
        print("y is negative")
else:
    print("x is negative")
    

