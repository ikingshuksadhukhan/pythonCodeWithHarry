list=["string",1, False, 5.6, None , 'c']
print(list)
print(list[2]) 

print(type(list[1]))
print(type(list[4]))
print(type(list[5])) #string

list[2]="changed" # a list elem can be changed
print(list)  ##list are meutable

a="KINGSHUK"
# a[3]="s" ##string is immeutable , ERROR
print(a[3])

print(list[0:3]) #slicing
