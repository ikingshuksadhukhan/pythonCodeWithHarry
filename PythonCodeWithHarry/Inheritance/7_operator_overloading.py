class number:
    def __init__(self,value):
        self.value=value
    def __add__(self,num):
        return self.value +num.value

n=number(1)
m=number(2)

print(n+m)

##there is some other stuffs too
##later i will do it