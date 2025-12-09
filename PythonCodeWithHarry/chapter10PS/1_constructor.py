class programmer:
    company="JP Morgan"

    def __init__(self,name,salary,college,bank_balance):
        self.name=name
        self.salary=salary
        self.college=college
        self.__bank_balance=bank_balance ##private

p1=programmer("kingshuk",100000,"IIEST Shibpur",781109)
print(p1.name,p1.salary,p1.company,p1.college)
p2=programmer("Chittajit",200000,"NIT Durgapur",787799)
print(p2.name,p2.salary,p2.company,p2.college) #p2.__bank_balance

