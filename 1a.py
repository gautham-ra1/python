n1 = float(input("Enter the first number: "))
n2 = float(input("Enter the second number: "))

#show menue
print("\n Choose an option")
print("1.add")
print("2.sub")
print("3.mult")
print("4.div")

choice = int(input("Choose a number between 1-4: "))
if choice == 1:
    result = n1 + n2
    print(f"Result: {n1}+{n2}={result}")
elif choice == 2:
    result = n1 - n2
    print(f"Result: {n1}-{n2}={result}")
elif choice == 3:
    result = n1 * n2
    print(f"Result: {n1}X{n2}={result}")
elif choice == 4:
    if n2 != 0:
        result = n1/n2
        print(f"Result: {n1}/{n2}={result}")
    else:
        print("Error: Second number cannot be zero")
else:
    print("Error: Invalid choice. Please choose a number between 1-4")