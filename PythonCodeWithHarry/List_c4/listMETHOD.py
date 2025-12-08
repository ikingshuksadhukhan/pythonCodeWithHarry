##LIST IS MEUTABLE
list=["string",1, False, 5.6, None , 'c']
print(list)

list.append("new string") ##it will be added in last
print(list)

print(list[0].strip("st")) ##strip works in string


list2=[33,22,4,98,10,23]
list2.sort()
print(list2)
#list is now changed [4, 10, 22, 23, 33, 98]
list2.reverse()
print(list2)
#list is now changed [98, 33, 23, 22, 10, 4]
list2.insert(3,8) ##idx,value
print(list2)
list2.remove(33) #digit 
print(list2)
 
print(sum(list2))
# list2.pop(2) ##index
print(list2.pop(2)) ##it also returns the pop value
print(list2)
print(98 in list2) ##true or false


l=["kingshuk","shubham","rohan","aryan","an"]
# new=[]
# for item in l:
#     newitem=item.strip("an")
#     new.append(newitem)
# print(new)

# ##chatgpt one
# cleanList=[item.strip("an") for item in l]
# print(cleanList)