num = int(input("Enter a number: "))
n = len(str(num))

sum_digits = 0
temp = num
while temp > 0:
    digit = temp % 10
    sum_digits += digit ** n
    temp //= 10

if num == sum_digits:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")