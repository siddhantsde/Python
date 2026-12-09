age = int(input("Enter age: "))
certificate = bool(input("You have certificate (True/False): "))

if age >= 18:
    if certificate == True:
        print("You are eligible for job")
    else:
        print("Cannot Hire cause of no certificate")
else:
    print("You are not eligible")