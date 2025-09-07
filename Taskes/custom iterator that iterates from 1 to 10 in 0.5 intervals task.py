my_list = [i * 0.5 for i in range(2, 21)]
my_iter = iter(my_list)
for num in my_iter:
    print(num, end=" ")