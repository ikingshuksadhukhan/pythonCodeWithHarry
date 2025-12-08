import random
def game():
    score=random.randint(1,100)
    print(f"Your score {score}")
    return score

##fetching the data from the file
with open("hi-score.txt") as f:
    highScore=(f.read())

# generating the score
score=game()

##converting into a string
high_score_string=str(score)

##rewriting to the file
if(highScore=="" or int(highScore)<score):
    f=open("hi-score.txt","w")
    f.write(high_score_string)

f.close()

