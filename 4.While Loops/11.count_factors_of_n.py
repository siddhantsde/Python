n = int(input("Enter n: "))

i = 1
count = 0
while i <= n:
    if n%i==0:
        count = count + 1
    i+=1
print(f"Count: {count}")