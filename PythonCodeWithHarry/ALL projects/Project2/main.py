from random import randint

cg=randint(1,100)
guess=0
while True:
    n=int(input("Guess the number "))
    guess+=1
    if(n<cg):
        print("Higher Number Please")
    elif(n>cg):
        print("Lower Number Please")
    elif(cg==n):
        print("You have the correct number ", end="")
        break
    
print(f"in {guess} attempts")