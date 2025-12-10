l=[11,12,13,14,15]

# index=0
# for item in l:
#     print(f"the item number at index {index} is {item}")
#     index+=1

##THIS ABOVE TASK CAN BE SIMPLIFIED USING ENUMERATE FUNCtion

# run this
# for item in enumerate(l):
#     print(f"the item number is {item}")
##The enumerate object yields pairs containing a count (from start, which
# defaults to zero) and a value yielded by the iterable argument.

for index,item in enumerate(l):
    print(f"the item number at index {index} is {item}")