class demo:
    a=4
o=demo()
print(o.a) ##prints the class attribute bcz instance attribute not present
o.a=0
print(o.a) ##instance attribuute is set soo
print(demo().a) #class attribute does not changee