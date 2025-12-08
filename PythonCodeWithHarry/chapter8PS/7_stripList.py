def strip(l,word):
    newlist=[]
    for item in l:
        if not(item==word):
            newlist.append(item.strip(word))
    return newlist

l=["kingshuk","shubham","rohan","aryan","an"]
newlist=strip(l,"an")
print(newlist)
##
new=[]
for item in l:
    newitem=item.strip("an")
    new.append(newitem)
print(new)
