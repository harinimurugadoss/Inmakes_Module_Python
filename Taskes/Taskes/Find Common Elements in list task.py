a=["cherry","apple","orange","banana"]
b=["banana","grape","apple","guava"]
c=[]
for fruits in a:
    if fruits in b:
        c.append(fruits)
print("Common elements:",c)