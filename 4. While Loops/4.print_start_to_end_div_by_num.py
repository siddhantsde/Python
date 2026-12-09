start = int(input("Enter start value : "))
end = int(input("Enter end value: "))
div = int(input("Enter divisible value: "))

i = start
while i<=end:
    if i%div==0:
        print(i)
    i+=1

print(f"now start value is {start}")