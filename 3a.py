import math
n = int(input("Enter how many numbers do you want: "))
numbers = []
for i in range(n):
    num = float(input(f"Enter the number {i+1}: "))
    numbers.append(num)
print("Number are :",numbers)
mean = sum(numbers)/n
print("mean :",mean)
variance = sum((x-mean)**2 for x in numbers)/n
print("Variance :",variance)
std_dev = math.sqrt(variance)
print("Standard Deviation :",std_dev)