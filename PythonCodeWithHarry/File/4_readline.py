##read single single line
f=open("3.txt")

# line1=f.readline() ##returns a string
# print(line1)
# line2=f.readline()
# print(line2)
# line3=f.readline()
# print(line3)
# line4=f.readline()
# print(line4)

# line5=f.readline()
# print(line5=="") ##true

line=f.readline() 
while(line!=""):
    print(line)
    line=f.readline()


f.close()
