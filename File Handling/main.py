#File Manipulation(file handling)
'''
"r" - Read - Default value. Open a file for reading, error if the file does not exist
"a" - Append - Open a file for appending, create the file if it does not exist
"w" - Write - Open a file for writing, create the file if it does not exist
"x" - Create - Create a specified file, return an error if the file already exists
'''
#to transfer data from text file to here:
#read:
'''file=open('welcome.txt','r') # here we need to use path becz there is bundle of file in same name or open the folder where file have in integrated terminal
print(file.read())'''
#create
'''file=open('File Handling/my_file.txt','x') #x here to create file
file.close() # new file as my_file is created'''
#Write:
file=open('File Handling/my_file.txt','w') #w here to write file
file.write('Hello everyone')
file.close()
#here we get output as text in my_file.txt

#append we can write using w but to create a text below it we need to use 'a' mode - append
#Append:-
file=open('File Handling/my_file.txt','a')
file.write(' Harini Here') #without\n it comes as next word
file.write('\nWelcome to python programming') #with \n it comes as next line
file.close()

#to delete/remove:
import os 
os.remove('File Handling/my_file.txt')
#the file is deleted