sum = 0
while True:
    num = int(input("Enter num: "))
    if num > 0:
        sum = sum + num
    elif num < 0:
        continue
    elif num == 0:
        break
print(f"Sum is {sum}")