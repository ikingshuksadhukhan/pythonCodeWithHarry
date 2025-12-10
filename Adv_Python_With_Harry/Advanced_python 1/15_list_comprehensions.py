l=[2,3,4,9,12]

# squaredList=[]
# for item in l:
#     squaredList.append(item*item)

##  LIST COMPREHENSIONS IS AN ELEGANT WAY TO CREATE A LIST 
squaredList=[item*item for item in l]

print(squaredList)