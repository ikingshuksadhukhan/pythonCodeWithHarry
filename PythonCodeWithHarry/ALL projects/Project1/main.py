## snake->water->gun->snake
def logic(user_input,computer_input):
    if(user_input==None):
        print("Type your choice correctly")
    else:   
        print(f"You chose {user_input}")
        print(f"Computer chose {computer_input}")
        if(user_input==computer_input):
            print("Draw")
        else:
            if (user_input=="snake"):
                if(computer_input=="water"):
                    print("You won")
                elif(computer_input=="gun"):
                    print("You lose")
            elif(user_input=="water"):
                if(computer_input=="snake"):
                    print("You lose")
                elif(computer_input=="gun"):
                    print("You won")
            elif(user_input=="gun"):
                if(computer_input=="snake"):
                    print("You won")
                elif(computer_input=="water"):
                    print("You lose")
                
import random
random_number=random.choice([-1,0,1]) 

computerDict={ -1:"snake", 0:"gun", 1:"water"} ##defined
computer_input=computerDict[random_number] ##indexing and fetching

# if(random_number==-1):
#     computer_input="snake"
# elif(random_number==0):
#     computer_input="water"
# elif(random_number==1):
#     computer_input="gun"


print("Choose -> \"s\" for snake,\"w\" for water,\"g\" for gun")
user_string=input("type your choice ")
userDict={"s":"snake","w":"water","g":"gun"} ##defined
user_input=userDict.get(user_string)

logic(user_input,computer_input)