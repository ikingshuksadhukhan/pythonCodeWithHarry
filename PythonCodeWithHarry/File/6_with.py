# f=open("1.txt")
# print(f.read())
# f.close()

### this same can be written as like this:
with open("1.txt") as f:
    print(f.read())

##you dont have to explicitly close the file,fclose()