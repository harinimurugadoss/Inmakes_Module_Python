# arithmetic operators:-
'''
1) Addition (+)
2) Subtraction (-)
3) Multiplication (*)
4) Division (/)
5) Modulus (%) - this meaning remainder
6) Exponentiation (**) - power calculation
7) Floor Division (//) - this will give the quotient without the decimal
'''

'''
a=10
b=5
print("Addition = ",a + b)  # Addition - output will be 15
print("Subtraction = ",a - b)  # Subtraction - output will be 5
print("Multiplication = ",a * b)  # Multiplication - output will be 50
print("Division = ",a / b)  # Division - output will be 2.0
print("Modulus = ",a % b)  # Modulus - output will be 0
print("Exponentiation = ",a ** b)  # Exponentiation - output will be 100000
print("Floor Division = ",a // b)  # Floor Division - output will be 2

# we do have other method like without entering the values like a=int(input("Enter value for a: ")) and b=int(input("Enter value for b: ")) here in output we will get the values from user
a=int(input("Enter your number: "))
b=int(input("Enter your number: "))
print("Addition = ",a + b)  # Addition - output will be 15
print("Subtraction = ",a - b)  # Subtraction - output will be 5
print("Multiplication = ",a * b)  # Multiplication - output will be 50
print("Division = ",a / b)  # Division - output will be 2.0
print("Modulus = ",a % b)  # Modulus - output will be 0. this meaning remainder
print("Exponentiation = ",a ** b)  # Exponentiation - output will be 100000 - power calculation
print("Floor Division = ",a // b)  # Floor Division - output will be 2. this will give the quotient without the decimal
'''

#Comparison operators:- also known as relational operators
'''
1) Equal to (==)
2) Not equal to (!=)
3) Greater than (>)
4) Less than (<)
5) Greater than or equal to (>=)
6) Less than or equal to (<=)

a=10
b=20
print("Equal to = ",a == b)  # Equal to - output will be False
print("Not equal to = ",a != b)  # Not equal to - output will be True
print("Greater than = ",a > b)  # Greater than - output will be False
print("Less than = ",a < b)  # Less than - output will be True
print("Greater than or equal to = ",a >= b)  # Greater than or equal to - output will be False
print("Less than or equal to = ",a <= b)  # Less than or equal to - output will be True
# here the output is either True or False 
'''

#Assignment operators:- if we assign the values for variables it should be in output
'''
1) Assign (=)
2) Add and assign (+=)
3) Subtract and assign (-=)
4) Multiply and assign (*=)
5) Divide and assign (/=)
6) Modulus and assign (%=)
7) Exponentiation and assign (**=)
8) Floor Division and assign (//=)

a=10
b=a+20
print("Assign = ",b)  # Assign - output will be 30
b+=5 # how this += works means b = b + 5 so we already know the value of b is 30
print("Add and Assign = ",b)  # Add and Assign - output will be 35
b-=5 # how this -= works means b = b - 5 so we already know the value of b is 35 , its taken from the previous output from add and assign
print("Subtract and Assign = ",b)  # Subtract and Assign - output will be 30
b*=2 # how this *= works means b = b * 2 so we already know the value of b is 30
print("Multiply and Assign = ",b)  # Multiply and Assign - output will be 60
b/=3 # how this /= works means b = b / 3 so we already know the value of b is 60
print("Divide and Assign = ",b)  # Divide and Assign - output will be 20.0
b%=6 # how this %= works means b = b % 6 so we already know the value of b is 20.0
print("Modulus and Assign = ",b)  # Modulus and Assign - output will be 2.0
b**=3 # how this **= works means b = b ** 3 so we already know the value of b is 2.0
print("Exponentiation and Assign = ",b)  # Exponentiation and Assign - output will be 8.0
b//=2 # how this //= works means b = b // 2 so we already know the value of b is 8.0
print("Floor Division and Assign = ",b)  # Floor Division and Assign - output will be 4.0
'''

#Logical operators:-
'''
1. AND - both a and b must be True , we get output True, else False
2. OR - either a or b must be True , we get output True, else False
3. NOT - reverse the result , we get output True if False and False if True

a=10
b=20
print(a>b and a<b)  # AND - output will be False because both conditions are not True
print(a>b or a<b)  # OR - output will be True because one condition is True
print(not(a==b))  # NOT - output will be True because condition are not True, so it reverses the result
'''

#Bitwise operators:-
'''
In python bitwise operators are used to perform bitwise operations on integers. the integers are first converted
to binary and then the operations are performed bit by bit or corresponding pairs of bits, hence the name bitwise 
operators. The result is then returned to the user in decimal form.

& AND = Both condition are True, we get output "TRUE" else we get "FALSE
| OR = Any conditions are True, we get output "TRUE"
^ EX-OR = Opposite of And Condition
~ NOT = Reverse the result, returns False if the result is true
<< Zero filled left shift
>> Signed right shift

0-False
1-True
'''
#AND
'''
a=10 # in and operation 1 means True 0 means False , so in bitwise we considered it as 1,0 not as ten when we change this to binarywe got 1010
b=11 # in binary we got 1011
print(a&b) # we got result as 1010 and the decimal output will be 10
#OR - is any one is true the output is true means if we got any 1 then we got 1

print(a|b) # we got result as 1011 and the decimal output will be 11

#NOT - it reverses the result 
a=-10 #we know the result is in reverse here in a we given as -10 so it remove 1 , negative symbol and gives the answer as 9
b=11#here the b is in positive as 11 so it add 1 , turn positive symbol to negative and gives the answer as -12
print(~a) # output 9
print(~b) # output -12
#EX-OR - if we got same numbers then we got 0, if we got different numbers then we got 1
a = 25 # binary number 11001 - he we add 0 in front becz there is only 5 didgit so 011001
b = 45 # binary number 101101 , after using EX-OR we got 110100 , after changing this binary number to decimal we got 52
print(a^b) # output 52
'''

''' Bitwise Shift Operators in Python

1) Zero Filled Left Shift (<<)
---------------------------------
- Shifts all bits to the left.
- Empty positions on the right are filled with 0s.
- Effect: Multiplies the number by 2^n.

Example:
a = 5        # binary: 0101
a << 1  -> 1010 (binary) = 10 (decimal)
a << 2  -> 10100 (binary) = 20 (decimal)

Formula: a << n = a × (2^n)


2) Signed Right Shift (>>)
---------------------------------
- Shifts all bits to the right.
- For positive numbers: left side filled with 0s.
- For negative numbers: sign bit is preserved.
- Effect: Divides the number by 2^n (floor division).

Example:
a = 20       # binary: 10100
a >> 1  -> 1010 (binary) = 10 (decimal)
a >> 2  -> 101 (binary) = 5 (decimal)

Formula: a >> n = a // (2^n)
'''

#Membership Operators:
'''
We have a list and we stored it in a variable called my_list , in my variable i need to show only my list
we  don't allowed to show any other variable is called membership operator. eg: School Attendance there we 
only take attendance for the name in there other name are not allowed.

In membership operator we use "in" keyword to check if a value exists in a sequence (like a list, tuple, or string).

member=["John", "Alice", "Bob"] # here we need to use square brackets to define our list because we are storing multiple values.
print("John" in member)  # Output: True - John is in the list
print("Eve" in member)  # Output: False - Eve is not in the list
''' 
#Identity Operators:
'''
Identity operators are used to compare the objects, not the values. 
They check if two references point to the same object, with the same
memory location.

In identity operator we use "is" keyword to check if two references point to the same object.

a=["monitor", "keyboard", "mouse"]
b=["monitor", "keyboard", "mouse"]
c=a
print(a is c)  # Output: True - becz we showed that both are same object
print(a is b)  # Output: False - they have same object but in different memory location
print(a==b)  # Output: True - they have same values but in different memory location but why here true is we asking if they are equal or not
'''

#Precedence of Python Operators
'''
this means it gives importance to certain operations over others like which has higher precedence will be executed first.

a=10+20*30
print(a)  # Output: 610 - Multiplication has higher precedence than addition, so it is performed first. simply means BODMAS rule
'''
# Associativity of Python Operators
'''
it performs the same way as precedence but it tells us how the operations are performed when they have the same precedence level so we need to do it from left to right or right to left.
a=35+23*7/15
print(a)  # Output: 45.73333 - The operations are performed from left to right
'''