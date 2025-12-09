##user gave his name, we splitted the first name and last name

##abstraction def:
##encapsulation def:

class employee:
    a=1

    @classmethod
    def show(cls):
        print(f"The value of class attribute a is {cls.a} ")

    @property
    def name(self):
        return f"Mr respected {self.first_name} {self.last_name}"
        
    @name.setter
    def name (self,valuE):
        self.first_name=valuE.split(" ")[0]
        self.last_name=valuE.split(" ")[1]

o=employee()
o.a=18

o.name="Kingshuk Sadhukhan"
print(o.name)
print(o.first_name)
print(o.last_name)

o.show() 