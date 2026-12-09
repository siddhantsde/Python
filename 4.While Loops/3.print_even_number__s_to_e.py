start = int(input("Enter start value : "))
end = int(input("Enter end value: "))

i = start
while i<=end:
    if i%2==0:
        print(i)
    i+=1

print(f"now start value is {start}")