class employee:

    @property
    def salaryAfterIncrement(self):
        z=(self.salary + self.salary * (self.increment/100))
        return f"The final salary is {z}"
        
    # @salaryAfterIncrement.setter
    # def salaryAfterIncrement(self,newSalary):
    #     self.increment={((newSalary/self.salary)-1 )*100}

##i have not understood the other stufffs->laterrr     
    

e=employee()
e.salary=15454
e.increment=20 
print(e.salaryAfterIncrement)
# e.salaryAfterIncrement=
# print(e.increment)