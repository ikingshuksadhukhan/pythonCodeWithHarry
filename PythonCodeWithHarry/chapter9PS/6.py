with open("6.txt") as f:
    content=f.read()
if("python" in content):
    print("Present")
else:
    print("absent")