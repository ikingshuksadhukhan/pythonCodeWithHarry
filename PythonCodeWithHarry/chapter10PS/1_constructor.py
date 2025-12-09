class programmer:
    company="JP Morgan"

    def __init__(self,name,salary,college,bank_balance):
        self.name=name
        self.salary=salary
        self.college=college
        self.__bank_balance=bank_balance ##private

##Just copied these two from PythonCodeWithHarry\Inheritance\6_propertyDeco.py
    @property
    def name(self):
        return f"Mr Respected {self.first_name} {self.last_name}"
    
    @name.setter
    def name(self,valuE):
        self.first_name=valuE.split(" ")[0]
        self.last_name=valuE.split(" ")[1]

p1=programmer("kingshuk sadhukhan",100000,"IIEST Shibpur",781109)
print(p1.name,p1.salary,p1.company,p1.college)
p2=programmer("Chittajit nath",200000,"NIT Durgapur",787799)
print(p2.name,p2.salary,p2.company,p2.college) #p2.__bank_balance


