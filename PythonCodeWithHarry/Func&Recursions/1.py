# def avg():
#     a=int(input("enter your number "))
#     b=int(input("enter your number "))
#     c=int(input("enter your number "))

#     avg=(a+b+c)/3
#     print(avg)
# avg()
# avg()
# avg()

##swapping two numbers
# a=5
# b=6
# print(a,b)
# a,b=b,a
# print(a,b)


def swap(a,b):  ##function defination
    temp=a
    a=b
    b=temp
    return a,b
a=5
b=6
a,b=swap(a,b)
print(a,b)