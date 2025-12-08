words=["donkey","ganda","bad"]
with open("5_censored.txt","r") as f:
    string=f.read()

for item in words:
    string=string.replace(item,"#"*len(item))
    ##new_string=string.replace(item,"####") ->> think, this is wrong

with open("5_censored.txt","w") as f:
    f.write(string)
    