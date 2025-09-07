def my_function(text):
    vowels = "aeiouAEIOU"   
    v_count = 0
    c_count = 0

    for char in text:
        if char.isalpha():   
            if char in vowels:
                v_count += 1
            else:
                c_count += 1

    return v_count, c_count

sentence = "I love python, programming is fun"
v, c = my_function(sentence)
print("Vowels:", v)
print("Consonants:", c)
