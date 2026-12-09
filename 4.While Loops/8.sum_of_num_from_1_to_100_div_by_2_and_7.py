i = 1
sum = 0
while i <= 100:
    if i % 2 == 0 and i % 7 == 0:
        sum = sum + i
    i += 1
print(f"Sum: {sum}")