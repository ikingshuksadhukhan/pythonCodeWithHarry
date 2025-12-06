##TUPLE IS IMMEUTABLE
a=[1,2,3]
print(type(a))

b=(1,2,3)
print(type(b))
c=() #empty tupple
d=(2,) ##single elem tupple

tuple=(1,15,32,15,32,"string",15)
print(tuple.count(15)) #count the occurance of x
print(tuple.index(32)) ##returns idx of first occurance of x 
# print(tupple.index(33)) #value error
print(len(tuple))
print(32 in tuple) #true or false


