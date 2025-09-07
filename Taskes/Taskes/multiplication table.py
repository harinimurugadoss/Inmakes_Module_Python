num = int(input("Enter a number: "))
text = ""
for i in range(1, 11):
    text += f"{num} x {i} = {num * i}\n"
print(text)