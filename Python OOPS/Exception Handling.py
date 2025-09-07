#errors and exception handling:
'''
   - The error occurs when we do mistake in program , how to handle it? - using exception handling methods.
   - It has 4 methods:
      *Try - Its run codes with error and give correct output
      *Except - Execute thid code when there is an exception
      *Else - No exceptions? Run this code
      *Finally - Run this code no matter what
'''

#try block:-
'''
we know compile time error(this occur when we miss comma,colon,semicolon,quatation,etc., - this commonly show error when we miss in program),
runtime error(we don't know there is a error until running code, in output its show like attribute error,arguniment error, name error, arithmetic error)
'''
#in normal way if we do this program:
#a=10/0
#print(0)
#we got output in zeroDivisionError like :Traceback (most recent call last):
'''
ZeroDivisionError: division by zero in terminal
'''
#so using exception handling:
'''try:
    a=10/0
except Exception as e:
    print(e) #here the programs run with error but we got clr output
#if we dont have exception means we need to use this
else:
    print(a)
finally:
    print('End')
'''

#print(dir(locals()['__builtins__'])) #here we got all the built in exceptions - dir-directory
'''['ArithmeticError', 'AssertionError', 'AttributeError', 'BaseException', 'BaseExceptionGroup', 'BlockingIOError', 'BrokenPipeError', 
'BufferError', 'BytesWarning', 'ChildProcessError', 'ConnectionAbortedError', 'ConnectionError', 'ConnectionRefusedError', 'ConnectionResetError',
'DeprecationWarning', 'EOFError', 'Ellipsis', 'EncodingWarning', 'EnvironmentError', 'Exception', 'ExceptionGroup', 'False', 'FileExistsError', 
'FileNotFoundError', 'FloatingPointError', 'FutureWarning', 'GeneratorExit', 'IOError', 'ImportError', 'ImportWarning', 'IndentationError',
'IndexError', 'InterruptedError', 'IsADirectoryError', 'KeyError', 'KeyboardInterrupt', 'LookupError', 'MemoryError', 'ModuleNotFoundError', 
'NameError', 'None', 'NotADirectoryError', 'NotImplemented', 'NotImplementedileNotFoundError', 'FloatingPointError', 'FutureWarning', 'GeneratorExit',
'IOError', 'ImportError', 'ImportWarning', 'IndentationError', 'IndexError', 'InterruptedError', 'IsADirectoryError', 'KeyError', 'KeyboardInterrupt', 
'LookupError', 'MemoryError', 'ModuleNotFoundError', 'NameError', 'None', 'NotADirectoryError', 'NotImplemented', 'NotImplementedt', 'IOError', 
'ImportError', 'ImportWarning', 'IndentationError', 'IndexError', 'InterruptedError', 'IsADirectoryError', 'KeyError', 'KeyboardInterrupt', 
'LookupError', 'MemoryError', 'ModuleNotFoundError', 'NameError', 'None', 'NotADirectoryError', 'NotImplemented', 'NotImplementedexError', 
'InterruptedError', 'IsADirectoryError', 'KeyError', 'KeyboardInterrupt', 'LookupError', 'MemoryError', 'ModuleNotFoundError', 'NameError', 
'None', 'NotADirectoryError', 'NotImplemented', 'NotImplementedError', 'None', 'NotADirectoryError', 'NotImplemented', 'NotImplementedError', 
'OSError', 'OverflowError', 'PendingDeprecationWarning', 'PermissionError', 'OSError', 'OverflowError', 'PendingDeprecationWarning', 'PermissionError',
'ProcessLookupError', 'PythonFinalizationError', 'RecursionError', 'ProcessLookupError', 'PythonFinalizationError', 'RecursionError', 'ReferenceError',
'ResourceWarning', 'RuntimeError', 'RuntimeWarning', 'ReferenceError', 'ResourceWarning', 'RuntimeError', 'RuntimeWarning', 'StopAsyncIteration', 'StopIteration',
'SyntaxError', 'SyntaxWarning', 'SystemError', 'SystemExit', 'TabError', 'TimeoutError', 'True', 'TypeError', 'UnboundLocalError', 'UnicodeDecodeError', 'UnicodeEncodeError',
'TypeError', 'UnboundLocalError', 'UnicodeDecodeError', 'UnicodeEncodeError', 'UnicodeError', 'UnicodeTranslateError', 'UnicodeWarning', 'UnicodeError', 'UnicodeTranslateError',
'UnicodeWarning', 'UserWarning', 'ValueError', 'Warning', 'WindowsError', 'ZeroDivisionError', 'ValueError', 'Warning', 'WindowsError', 'ZeroDivisionError', '_IncompleteInputError',
'__build_class__', '__debug__', '__doc__', '__import__', '__loader__', '__name__', '__package__', '__spec__', 'abs', 'aiter', 'all', 'anext', 'any', 'ascii', 'bin', 'bool',
'breakpoint', 'bytearray', 'bytes', 'callable', 'chr', 'classmethod', 'compile', 'complex', 'copyright', 'credits', 'delattr', 'dict', 'dir', 'divmod', 'enumerate', 'eval',
'exec', 'exit', 'filter', 'float', 'format', 'frozenset', 'getattr', 'globals', 'hasattr', 'hash', 'help', 'hex', 'id', 'input', 'int', 'isinstance', 'issubclass', 'iter', 
'len', 'license', 'list', 'locals', 'map', 'max', 'memoryview', 'min', 'next', 'object', 'oct', 'open', 'ord', 'pow', 'print', 'property', 'quit', 'range', 'repr', 'reversed', 
'round', 'set', 'setattr', 'slice', 'sorted', 'staticmethod', 'str', 'sum', 'super', 'tuple', 'type', 'vars', 'zip']'''
#print(len(dir(locals()['__builtins__']))) #here we got total number of built in exceptions - output : 160
'''
Types of Exceptions:
1)NameError Exceptions
2)ZeroDivisionError Exceptions
3)ValueError Exceptions
4)IndexError Exceptions
5)FileNotFoundError Exceptions
'''

#1)NameError Exceptions:
'''try:
    print(x) #there is no value for x  
except NameError as e:
    print('x is not defined') #this is runtime error
'''
#2)ZeroDivisionError Exceptions:
'''try:
    print(10/0) #division by zero
except ZeroDivisionError as e:
    print('Division by zero is not allowed') #this is runtime error
'''
#3)ValueError Exceptions:
'''try:
    a=int('abc') #int means numeric
except ValueError as e:
    print('Invalid input for integer conversion') #this is runtime error
'''
#4)IndexError Exceptions:
'''try:
    my_list = [1, 2, 3]
    print(my_list[5]) #index out of range - there is only 0,1,2 intex range
except IndexError as e:
    print('Index is out of range') #this is runtime error
'''
#5)FileNotFoundError Exceptions:
'''try:
    a=open('file.txt') #there is no file like this
except FileNotFoundError as e:
    print('File not found') #this is runtime error
else:
    print(a.read())'''
#if its show interrupt its interrupt error
#if its show run its run time error

#MULTIPLE EXCEPTION HANDLING - we can solve multiple error in here
try:
    print(10/0)
    my_list = ['chocolate', 'lemon', 'orange', 'strawberry']
    print(my_list[5])
    a = open('file.txt')
except (ZeroDivisionError, IndexError, FileNotFoundError) as e:
    print('An error occurred:', e)