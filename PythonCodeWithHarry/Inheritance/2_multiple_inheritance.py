##ME-> programmer is linked with every parent class, wowwwwwww everythinggg

class Employee: #base class or PArent class
    company="ITC"

    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

class coder:
    language="RUST"
    def printLanguage(self):
        print("Gustir Pindir Matha Mundur Chochhori")
 
class Programmer(Employee,coder): ##inherited class
    company="JP Morgan"

    def showLanguage(self):
        print(f"The name is {self.name} and the language is {self.language}")
 

a=Employee("Rohan",10000)
b=Programmer("Kingshuk",5555)

print(a.company,b.company,b.language)
b.showLanguage()
b.show()
b.printLanguage()