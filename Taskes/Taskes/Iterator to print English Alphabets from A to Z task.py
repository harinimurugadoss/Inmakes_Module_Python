my_list=[chr(i) for i in range(65, 91)]
my_list=iter(my_list)
for i in range(26):
    print(my_list.__next__(), end=" ")
