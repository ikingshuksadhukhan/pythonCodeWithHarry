try: 
    m=int(input("Enter a integer "))

except Exception as e:
    print(e)

else:
    print("I am inside else, Try block have run succesfully")
    
##sometimes we want to run a piece of code when try was succesful
