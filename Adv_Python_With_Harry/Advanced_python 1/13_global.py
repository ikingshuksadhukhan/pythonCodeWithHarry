# a=69
# def fun():
#     a=6
#     print(a)
# print(a) #69
# fun() #6

# a=69
# def fun():
#     global a
#     a=6
#     print(a)

# print(a) ##69
# fun()  ##6

a=69
def fun():
    global a
    a=6
    print(a)

fun()  ##6
print(a) ##6

##global keyword is used to modify the variable outside its current scope
