from typing import List,Union,Dict,Tuple

l : list[int] = [1,5.87,9] ##look i have entered float

d : dict[int,str] = {"kingshuk" , 78}

# print(l[1],type(l[1])) ##float

##these annotions help the code self documenting and allow developers to understand the data structure used at a glance

# identifier1 =10
identifier : Union[str,int] =10
