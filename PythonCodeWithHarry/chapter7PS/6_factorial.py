n=int(input("Enter the number "))

if(n==0):
    print(f"Factorial is 1")
else:
    product=1
    for i in range (1,(n+1)):
        product*=i
    print(f"Factorial is {product}")