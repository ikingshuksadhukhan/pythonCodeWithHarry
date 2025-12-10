try: 
    m=int(input("Enter a integer "))
    n=int(input("Enter a integer "))
    print(m/n)

except ValueError as v:
    print("it is a value error ")
    print(v)

except ZeroDivisionError as z:
    print("it is a zero division error")
    print(z)
    
except Exception as e: 
    print(e)          


print("Thank U")
