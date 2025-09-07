'''import msg1
import msg2
msg1.message1()
msg2.message2() 
'''
# before we runned the output is shown becz msg1 & msg2.py files located in same folder but now we moved

#calling folders to import functions from other folders.
'''from SMS import msg1
from SMS import msg2
msg1.message1() # why we calling msg1 instand of SMS becz see it we importing msg1 from SMS so we need to call msg1
msg2.message2()
'''

#using __init__.py:
from SMS import * # now we can access all functions directly
msg1.message1()
msg2.message2()