# Tkinter
'''
  - It's a python GUI framework (graphical user interface).
  - Using this we can install modules in python which has all components.packages.
  - Used to create a simple desktop applications.
  - Widget,layout,events,etc., we use all these to create the GUI.
'''

from hashlib import file_digest
import tkinter as tk
from matplotlib.widgets import TextBox

root=tk.Tk()  #create a window and here root is common variable name

#menubar:-
menubar=tk.Menu(root) #create a menu bar widget
file_menu=tk.Menu(menubar,tearoff=0) #create a file menu widget
file_menu.add_command(label="New", command='dummy_function') #add a new command to the file menu
file_menu.add_command(label="Open", command='dummy_function') #add an open command to the file menu
file_menu.add_command(label="Save", command='dummy_function') #add a save command to the file menu
file_menu.add_separator() #add a separator to the file menu
file_menu.add_command(label="Exit",command=root.destroy) #add an exit command to the file menu

menubar.add_cascade(label="File",menu=file_menu) #add the file menu to the menu bar

root.config(menu=menubar) #configure the root window to display the menu bar

#textbox:-
textbox=tk.Entry(root) #create a text box widget
textbox.pack() #pack the text box in the window

#checkbox:-
checkbox=tk.IntVar()
checkbox=tk.Checkbutton(root, text='Enable Feature', variable=checkbox)
checkbox.pack()

#create button:
button=tk.Button(root,text="click me") #create a button widget
button.pack() #pack the button in the window

root.mainloop() #to run the window
#this crate a new website like tk 