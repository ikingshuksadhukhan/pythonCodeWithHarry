class vector_2d:
    def __init__(self,x,y):
        self.x=x
        self.y=y

class vector_3d(vector_2d):
    def __init__(self,x,y,z):
        super().__init__(x,y)
        self.z=z
    def print_vector(self):
        print(f"{self.x}i +{self.y}j +{self.z}k")


a=vector_3d(12,24,36)
a.print_vector()
vector_3d.print_vector(a)
