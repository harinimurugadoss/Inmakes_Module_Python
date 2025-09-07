nums = [19, 10, 57, 39, 190, 60, 78, 26, 90]
result = list(filter(lambda x: x % 19 == 0 or x % 13 == 0, nums))
print("Numbers divisible by 19 or 13:", result)