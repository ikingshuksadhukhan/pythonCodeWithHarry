##Inheritance is a way of deriving new class from an existing class

class Employee: #base class or PArent class
    company="ITC"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

# class Programmer:
#     company="JP Morgan"

#     def show(self):
#         print(f"The name is {self.name} and the salary is {self.salary}")
    
#     def showLanguage(self):
#         print(f"The name is {self.name} and the language is {self.language}")
 
class Programmer(Employee): ##inherited class
    company="JP Morgan"

    def showLanguage(self):
        print(f"The name is {self.name} and the language is {self.language}")
 

a=Employee()
b=Programmer()

print(a.company,b.company)