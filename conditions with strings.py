#condition in strings

'''
a="string"
b="no string"
if a==b: #we need to check both strings are equal we use == & != means not equal
    print(True)
else:
    print(False)
'''   
#Slicing:-

a="Hello World" # slicing means we can take a part of the string , we can use [start:end] syntax
'''
start to end in forward = 0 to end value
end to start in reverse = -1 to start value
'''
#reverse

print(a[::-1]) # this will print the string in reverse order , like we get output as 'dlroW olleH'
#why using this :: means we are using slicing in reverse order
#when we give a[0] we are telling py to take the first character from string
print(a[0],a[1],a[2],a[3],a[4]) # this will print 'H e l l o'
print(a[5:]) # this will print ' World' - here we are slicing the string from 5th index to end
print(a[5:] + a[:5]) # this will print ' WorldHello' - here we are slicing the string from 5th index to end and then adding the first 5 characters , known as concatenation
