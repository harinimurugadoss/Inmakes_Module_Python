# Pattern 1
n = 5
for i in range(1, n+1):
    print("*" * i)
for i in range(n, 0, -1):
    print("*" * i)
print("....................................................")

# Pattern 2
rows = 4
n = 1
for i in range(1, rows + 1):
    line = []
    for _ in range(i):
        line.append(str(n))
        n += 1
    print(" ".join(line))
print("....................................................")

# Pattern 3
rows = 5
for i in range(1, rows+1):
    print(" " * (rows-i), end="")
    print("* " * i)
print("....................................................")

# Pattern 4
n = 6
for i in range(n, 0, -1):
    for j in range(i, n+1):
        print(j, end="")
    print()