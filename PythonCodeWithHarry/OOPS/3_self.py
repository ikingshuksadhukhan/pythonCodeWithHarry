class employee:
    language="python"
    salary=1000

    def getinfo(self):  ##employee.getinfo() takes 0 positional arguments but 1 was given
        print(f"The language is {self.language} and salary is {self.salary}")

    @staticmethod  ##object ka kam nehi hain , we marked it
    def greet():   
        print("goodmorning")

kingshuk=employee()
#kingshuk.language="Java"
kingshuk.getinfo() 
# employee.getinfo(kingshuk) ->for this arg passing we are using self
kingshuk.greet()

##self refers to the instance(obj) of the class . it is automatically passed with a function call from an object