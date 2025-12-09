class calculator:
    def __init__(self,value):
        self.value=value

    @staticmethod
    def greet():
        print("Method without self, Welcome to Python world")

    def square(self):
        print(f"The square of this number is {self.value*self.value}")
    def cube(self):
        from math import pow
        print(f"The cube of this number is {pow(self.value,3)}")
    def sqroot(self):
        print(f"The sqROOt of this number is {self.value**1/2}") ## goes to power
      

n=int(input("Enter the number "))
a=calculator(n)
a.greet()
a.square()
a.cube()
a.sqroot()
