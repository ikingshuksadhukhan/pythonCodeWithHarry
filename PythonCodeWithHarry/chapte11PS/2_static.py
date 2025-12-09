class animals:
    pass
class pets(animals):
    pass
class dog(pets):

    @staticmethod ##mujhe nehi chahiye self
    def bark():
        print("BHow BHow")

d=dog()
d.bark()