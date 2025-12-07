dict={
    "kingshuk":90, 
    "debojyoti":91,
    "sujoy":92,
    "list":[1,2,3],
    0:"palash"       ##key value pairs
}
print("length is",len(dict))

print(dict.items()) ##returns a list of (key,value) tupples
print(dict.keys()) ##only the left ones
print(dict.values()) ## only the right ones

dict.update({"sujoy": 10, "akl": 24 }) ##update the (key:value) pairs and adds too if it is not present in the dictionay
##there is curly paranthesis inside open paranthesis
print(dict)




 ## WHAT IS THE DIFFERENCE BETWEEN THESE TWO?
print(dict.get("kingshuk"))
print(dict["kingshuk"])

##if the elem is not present in dictionary
print(dict.get("king")) ##print none
# print(dict["king"]) ##returns key error
dict.clear()
print(dict)

##pop and popitem dekh lena