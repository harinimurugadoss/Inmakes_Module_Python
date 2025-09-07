#Regular expression:-
'''
    - In string or text we storing data in variable , where in that vaiable the contained text or numbers 
    to search that we use regular expression.
    - To check if contains the specified search pattern.
    - We install this package and call the variable name.
    - package is re

Regular Expression
 -findall: - Returns a list containing all matches.
 -search: - Returns a Match object if there is a match anywhere in the string.
 -split: - Returns a list/paragraph where the string has been split at each match.
 -sub: - Replaces one or many matches with a string.
'''

import re

#findall
a=text='The rain in Spain'
b=re.findall('ai',a) #here we need to give the pattern to search in the variable a
print(b) #['ai', 'ai'] - here we got output as list

if (b):
    print("yes")
else:
    print("no")
    
#split:-
a=text='The rain in Spain'
b=re.split(' ',a) #here we split the text where there is space \s use for space
print(b) #['The', 'rain', 'in', 'Spain'] - here we got output as list

#sub:-
a=text='The rain in Spain'
b=re.sub('rain','sun',a) #here we replace the first occurrence of 'first parameter' with 'second parameter'
print(b) #The sun in Spain

#search:-
a=text='The rain in Spain'
b=re.search('rainbow',a) #here we search for the first occurrence of 'rain'
print(b) #None - here we got output as None

#we can also find with [] by:
a='The rain in Spain'
b=re.findall('[aeiou]',a) #here we find all vowels in the text
print(b) #['e', 'a', 'i', 'i', 'a'] - here we got output as list
c=re.findall('[^aeiou]',a) #here we find all text exccept aeiou in the text
print(c) #['T', 'h', 'r', 'n', 'n', 'S', 'p', 'n'] - here we got output as list
d=re.findall('[a-m]',a) #here we find all letters from a to m in the text
print(d) #['e', 'a', 'i', 'i', 'a'] - here we got output as list
e=re.findall('[a-zA-Z0-9]',a) #here we find all alphanumeric characters in the text
print(e) #['T', 'h', 'e', 'r', 'a', 'i', 'n', 'i', 'n', 'S', 'p', 'a', 'i', 'n'] - here we got output as list