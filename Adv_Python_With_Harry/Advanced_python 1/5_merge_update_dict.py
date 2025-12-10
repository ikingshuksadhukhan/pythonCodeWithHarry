dict1={
    "a":1,
    "b":6
}
dict2={
    "c":3,
    "b":4
}
mergeD= dict1 | dict2
##me-> the right one will get high priority
##If the same key exists in both dicts,
## the value from the right dictionary overrides the left one

print(mergeD)

dict3={
    'c': 3, 
    'b': 6,
    'a': 1
}
dict4={
    'c': 30, 
    'b': 60,
    'a': 10,
    'v':68
}
dict3 |=dict4 ##updates the dictionary left one
print(dict3)


