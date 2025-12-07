## unordered printing 
## cant contain duplicate values
## can not access by index
## no way to change items in sets

## YOU CAN NOT HAVE A LIST INSIDE A SET , bcz SETS REQUIRE ALL THEIR ELEMENTS TO BE IMMUTABLE AND HASHABLE. LIST ARE MUTABLE and NOT HASHABLE

set0={1,2,3}
s={}  #empty dictionary
emptyset= set() ##empty set 

set1={12,1,2,5,1,12,98,16,2}
print(set1) ## unordered printing 

##20 and 20.0 is same in python
set2= set()
set2.add(20)
set2.add(20.0)
set2.add('20')
print("LEngth of the set is",len(set2))

