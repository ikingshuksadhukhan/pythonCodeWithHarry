##read all lines in once
f=open("3.txt")

l1=f.readlines() ##returns a list 
print(l1)

line1=f.readline() ##returns a string
print(line1)
line2=f.readline()
print(line2)
line3=f.readline()
print(line3)
line4=f.readline()
print(line4)

line5=f.readline()
print(line5=="")




f.close()
