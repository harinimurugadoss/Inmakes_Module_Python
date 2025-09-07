text=input("Enter a text: ")
vowels="aeiouAEIOU"
vowel_count=0
consonant_count=0

for char in text:
    if char in vowels:
        print(char)
        vowel_count += 1
    elif char.isalpha():
        consonant_count += 1

print("Vowels:", vowel_count)
print("Consonants:", consonant_count)