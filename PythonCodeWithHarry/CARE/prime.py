n=int(input("Enter the number "))

if(n<2):
    print("Not prime")
else:
    for i in range(2,n):
        if(n%i==0):
            print("Not prime")
            break
    else:
        print("prime")
# The else part executes only if the for loop finishes normally

# else will NOT run if the loop exits early using break