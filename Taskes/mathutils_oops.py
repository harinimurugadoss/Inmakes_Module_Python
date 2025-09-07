class MathUtils:
    @staticmethod
    def calculateSum(numbers):
        total = 0
        for num in numbers:
            total += num
        return total

numbers_list = [4, 50, 19, 28]
sum_result = MathUtils.calculateSum(numbers_list)
print("Sum of numbers:", sum_result)