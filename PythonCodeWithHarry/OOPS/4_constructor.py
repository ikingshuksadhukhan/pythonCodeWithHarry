class employee:
    language="yaml"
    salary=10

##  def __init__(self): ##default constructor 
 ##     print("constructor of employee")
        
    def __init__(self,name,language,salary): ##dunder method, automatically called
        self.name=name
        self.language=language
        self.salary=salary
        print("Object is created")


    def getinfo(self):
        print(f"The language is {self.language} and salary is {self.salary}")


    @staticmethod
    def greet():   
        print("goodmorning")

    

kingshuk=employee("KINGSHUK SADHUKHAN","PythoN",100000)##obj
print(kingshuk.name,kingshuk.language,kingshuk.salary)

kingshuk.getinfo() ##with-self
kingshuk.greet() ##staticmethod
