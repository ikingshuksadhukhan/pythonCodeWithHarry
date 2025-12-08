
f=open("poems.txt")
data=f.read()

print("twinkle" in data)

idx=data.find("twinkle")
print("twinkle is at the index",idx)



f.close()