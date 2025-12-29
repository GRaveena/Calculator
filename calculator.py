#simple calculator program

print("Simple Calculator")

#Taking inputs 
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("\nChoose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice (1/2/3/4): ")

#Performing the calculation 
if choice =="1":
    result = num1 + num2 
    op = "+"
elif choice == "2":
    result = num1 - num2
    op = "-"
elif choice == "3":
    result = num1 * num2
    op = "*"
elif choice == "4":
    if num2 == 0:
        print("Error: Cannot divide by zero!") 
        exit()
    result = num1 / num2 
    op = "/"
else:
    print("Invalid choice!")
    exit()
    
#Displaying the result 
print(f"\nResult: {num1} {op} {num2} = {result}")
