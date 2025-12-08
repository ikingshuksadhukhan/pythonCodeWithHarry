'''
***
**
*

'''

##recursion is good as because there is no next line after the last star printing-ME
def pattern(n):
    if(n==0): return
    print("*"*n)
    return pattern(n-1)

n=int(input("enter the number "))
pattern(n)

# for i in range(n+1):
#     print("*"*(n-i))

# for i in range(n+1):
#     print("*"*(n-i),end="")
#     print()
