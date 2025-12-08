word="donkey"
with open("4_donkey.txt","r") as f:
    string=f.read()

new_string=string.replace(word,"mahesh")

with open("4_donkey.txt","w") as f:
    f.write(new_string)
    