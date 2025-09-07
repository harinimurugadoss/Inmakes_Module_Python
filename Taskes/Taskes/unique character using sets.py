my_set=input("enter the characters:")
if len(my_set) == len(set(my_set)):
    print("True, all characters are unique")
else:
    print("False, all characters are not unique")