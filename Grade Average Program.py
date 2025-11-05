ComputerProgramming = int (input("Enter your grade in ComputerProgramming: "))
Math = int (input("Enter your grade in Math: "))
Nstp = int (input("Enter your grade in Nstp: "))

result = ComputerProgramming + Math + Nstp
average = result / 3

if average > 100 or average <= 50:
    print("Invalid Grade")
elif average >= 98:
    print("With Highest Honor")
elif average >= 95:
    print("With High Honor")
elif average >= 90:
    print("With Honors")
elif average >= 75:
    print("Passed")
else:
    print("Failed")