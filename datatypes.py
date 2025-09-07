#int
'''
integers=1
print(integers)
print(type(integers))
'''
#float
'''
fl=10.1
print(type(fl))
'''
#complex
'''
com=1j
print(com)
print(type(com))
'''
'''
#string: - here we can use single or double quotes.
strg="Hello"
print(strg)
print(type(strg))

#First letter of string is capitalized (h-H)
strg1='hello world'
txt1=strg1.capitalize() #for capitalizing first letter
print(txt1)

# converts all characters to lowercase
strg2='HELLO WORLD'
txt2=strg2.lower()
print(txt2)

# converts all characters to uppercase
strg3='hello world'
txt3=strg3.upper()
print(txt3)
'''

#d='i love python, python is my favorite language, python is easy to learn, python is fun, python is powerful'
#txt3=d.count('python')  # counts the number of occurrences of 'python'
#txt4=d.replace('python', 'java')  # replaces 'python' with 'java'
#txt5=d.title()  # converts the first character of each word to uppercase
#text6=d.split()  # splits the string into a list of words like we have eg. i love python - this change to ['i', 'love', 'python'] which seperate each words in the string.

'''
#strip method
g=' python '
txt6=g.strip() # strip means we adding the string in the print sentence using call function
print('I am learning',g,'programming language')
'''

#intex method
'''
h="i love my mom"
txt6=h.index('i')
print(txt6)  # returns the index of the first occurrence of 'i' - its actually starts from 0.
'''
#capital method to small & small to caps
'''
i="HELLO world"
txt7=i.swapcase()
print(txt7) # see here the output is hello WORLD - the small case letters are converted to capital and vice versa
''' 