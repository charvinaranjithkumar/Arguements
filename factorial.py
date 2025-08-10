def factorial(num):
    if num==0 or num==1:
        return 1
    else:
        return num*factorial(num-1)
n=int(input("Enter a number: "))
if n<0:
    print("Factorial doesn't exist for the negative numbers!")
else:
    print(f"The factorial of {n} is {factorial(n)}")