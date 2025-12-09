class calculator:
    def __init__(self,value):
        self.value=value

    def square(self):
        print(f"The square of this number is {self.value*self.value}")
    def cube(self):
        from math import pow
        print(f"The cube of this number is {pow(self.value,3)}")
    def sqroot(self):
        print(f"The sqROOt of this number is {self.value**1/2}") ## goes to power
        # from  math import sqrt
        # print(sqrt(self.value))

n=int(input("Enter the number "))
a=calculator(n)
a.square()
a.cube()
a.sqroot()
