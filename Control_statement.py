#control statements:
'''
1. Break Statement
    -When the break statement is executed, the loop is terminated immediately, and the control is transferred to the statement following the loop.
    -The break statement is used when we want to exit from the loop before it has iterated over all elements.
    -Once the break statement is executed, the loop condition or remaining iterations are not checked further.

2. Continue Statement
    -When the continue statement is executed, the remaining code inside the current loop iteration is skipped.
    -The loop does not terminate, instead, it moves to the next iteration directly.
    -The continue statement is generally used to skip specific cases inside a loop without breaking the entire loop.

3. Pass Statement
    -When the pass statement is executed, nothing happens, but the program does not raise an error.
    -The pass statement is different from a comment, which is ignored by the interpreter entirely.
    -The pass statement is not ignored, but it results in no operation (NOP).
'''
#break statement:
'''
#while:
a=0
while a<10:
    print(a, end=" ")
    a+=1
    if a==5:
        break  # this will stop the loop when a is equal to 5
print("Loop ended")  # this will print after the loop ends
#commonly what this mean is we need to find where is the values btw something but don't know the exact position so using break statement we need to search means its correctly stops there
'''

'''
#for loop:-
a=[1,2,3,4,5,6,7,8,9,10]
for i in a:
    if i==9:
        print("break out of loop")
        break  # this will stop the loop when i is equal to 9
    print(i)
'''
'''
The reason is in where the break is placed and how the condition is written 👇
Your code again:
a = [1,2,3,4,5,6,7,8,9,10]
for i in a:
    if i < 9: 
        print("break out of loop")
        break   # this will stop the loop when i is less than 9
    print(i)
On the first iteration, i = 1.
The condition i < 9 is True.
So "break out of loop" is printed.
Then the break stops the entire loop immediately
The line print(i) is never reached, so you don't see numbers like 1, 2, … 8.
'''
#continue:-
'''
#while:
a=0
while a<15:
    a+=1
    if a==10:
        print("continue the loop")
        continue
    print(a)
''' 
#for:
'''
a=[1,2,3,4,5]
for i in a:
    if i==3:
        print("continue the loop")
        continue
    print(i)
'''
#pass
'''
#while:
a=0
while a<5:
    if a==2:
        pass
    else:
        print(a)
    a += 1 #the output will be 0 1 3 4
'''

#for:
'''
a=[0,1,2,3,4,5]
for i in a:
    if i==4:
        pass
    else:
        print(a)
# the output will be [0, 1, 2, 3, 4, 5]
[0, 1, 2, 3, 4, 5]
[0, 1, 2, 3, 4, 5]
[0, 1, 2, 3, 4, 5]
[0, 1, 2, 3, 4, 5]
'''