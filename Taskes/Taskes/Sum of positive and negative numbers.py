from functools import reduce

nums = [5, 70, -40, 30, -80, 10, -60]

positive_sum = reduce(lambda x, y: x + y, filter(lambda n: n > 0, nums))
negative_sum = reduce(lambda x, y: x + y, filter(lambda n: n < 0, nums))

print("Sum of positive numbers:", positive_sum)
print("Sum of negative numbers:", negative_sum)