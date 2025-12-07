p1="Make a lot of money"
p2="click here"
p3="You have won lottery"
p4="share otp"

message=input("type here: ")
if((p1 in message )or (p2 in message) or (p3 in message) or (p4 in message)):
    print("It is spam")
else:
    print("legit")


# list=["a","b","c","d","e"]
# if("a" in list):
#     print("Present ")
# else:
#     print("Absent")