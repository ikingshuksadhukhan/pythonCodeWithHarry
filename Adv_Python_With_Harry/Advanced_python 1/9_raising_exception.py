 
m=int(input("Enter a integer "))
n=int(input("Enter a integer "))

if(n==0):
    raise ZeroDivisionError("Hey we cant divide by zero ") ##intentionally crash the programme
else:   
    print(m/n)

print("Thank U")
