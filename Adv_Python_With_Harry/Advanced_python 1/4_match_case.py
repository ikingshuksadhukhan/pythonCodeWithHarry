
def func(status):
    match(status):
        case 200:
            return "You are high "
        case 400:
            return "You are TOO high "
        case _: 
            return "You are no more "
        
status=int(input("bhjsvhj"))
print(func(status))