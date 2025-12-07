# for(int i=0;i<=5;i++){}

#range func goes from o to (n-1)
for i in range(4):
    print(i,end=" ")
else:
    print("Done",end="") ##this is printed when the lopp exhausts

print()

for i in range(0,21): ##slicining, last index not inclu.
    print(i,end=" ")
print()

for i in range(0,21,4): ##slicining, last index not inclu.
    print(i,end=" ")
print()

list=["string",1, False, 5.6, None , 'c']
tuple=(1,15,32,15,32,"string",15)

for i in list:
    print(i,end=" ")
print()

for i in tuple:
    print(i,end=" ")
print()

string="KINGSHUK"
for i in string:
    print(i,end=" ")
print()