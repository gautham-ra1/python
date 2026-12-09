n = int(input("Enter a number :"))

#set the first two index of fibonoci series
first = 0
second = 1

if n <= 0:
    print("Enter a positive number")
elif n == 1:
    print("Febonocci Series :",first)
else:
    print("Febonocci Series :",first,second,end = ' ')
    for i in range(2,n):
        next = first + second
        first = second
        second = next
        print(next,end = ' ')
