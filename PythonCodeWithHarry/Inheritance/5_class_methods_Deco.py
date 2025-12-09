# class employee:
#     a=1
#     def show(self):
#         print(f"The value of class attribute a is {self.a} ")

# o=employee()
# o.a=45
# o.show() ##instance attr


### 7:39:17 time stamp ###

class employee:
    a=1
    @classmethod
    def show(cls):
        print(f"The value of class attribute a is {cls.a} ")

o=employee()
o.a=45
o.show() ##class attr

##class method is bound to the class and not the object of the class