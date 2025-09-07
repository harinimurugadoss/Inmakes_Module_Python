#here we running the output where we calling data from Extra.py

# while we importing the pycache folder is created to read all the imports

#Method 1:
import Extra #importing the file name

Extra.class_1()
Extra.class_2() # we need to add the file name before the function name to run here

#Method 2:
from Extra import class_1 #importing specific functions directly
from Extra import class_2 # its a direct way without blabering
class_1()
class_2()

#Rename type:
from Extra import class_1 as cl # here we renaming the function name
cl() # we called using the rename we did its run asusual
