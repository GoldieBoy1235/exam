medical_cause = input("Do you have ant medical cause? Y or N: ")

atten = int(input("Enter the number of attendance you have :"))

if medical_cause == "Y":
    print("You are allowed")
else:
    if atten >= 75:
     print("Allowed")
    else:
        print("Not allowed")
