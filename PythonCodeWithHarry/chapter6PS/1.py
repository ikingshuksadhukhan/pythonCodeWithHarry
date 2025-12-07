a=int(input("enter the number "))
b=int(input("enter the number "))
c=int(input("enter the number "))
d=int(input("enter the number "))  
if(a>b):
    if(a>c):
        if(a>d):
            print(f"{a} is greatest ")
        else:
            print(f"{d} is greatest")
    else:
        if(c>d):
            print(f"{c} is greatest ")
        else:
            print(f"{d} is greatest")
else:
    if(b>c):
        if(b>d):
            print(f"{b} is greatest ")
        else:
            print(f"{d} is greatest")
    else:
        if(c>d):
            print(f"{c} is greatest ")
        else:
            print(f"{d} is greatest")

if(a>b and a>c and a>d):
    print(f"{a} is greatest ")
elif(b>a and b>c and b>d):
    print(f"{b} is greatest ")
elif(c>a and c>b and c>d):
    print(f"{c} is greatest ")
elif(d>a and d>b and d>c):
    print(f"{d} is greatest ")


