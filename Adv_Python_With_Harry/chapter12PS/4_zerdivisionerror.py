try: 
    m=int(input("Enter a integer "))
    n=int(input("Enter a integer "))
    print(m/n)
    
except ZeroDivisionError as e:
    print("infinite")