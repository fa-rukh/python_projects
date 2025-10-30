def fib(n):
    a=0
    b=1
    
    print (a)
    print (b)

    for i in range(2,n):
        c=a+b
        a=b
        b=c

        print (c)

num = int(input("Enter how many terms you want in the Fibonacci series: "))


fib(num)    

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")
