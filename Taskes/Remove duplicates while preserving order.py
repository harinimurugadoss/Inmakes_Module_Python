my_list = [1, 2, 2, 3, 4, 3, 5, 1, 6]
unique_list = []
for item in my_list:
    if item not in unique_list:
        unique_list.append(item)
print(unique_list)
