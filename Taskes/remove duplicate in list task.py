My_list=input("enter your list items here:").split() #split() - used here to split the input string into a list of items
new_list = []
for number in My_list:
    if number not in new_list:
        new_list.append(number)
print("new list after removing duplicates:",new_list)