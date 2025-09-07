text=input("enter the text:")
result = ""

for ch in text:
    if ch not in result:
        result = result + ch

print("String after removing duplicates:", result)