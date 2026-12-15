import random
arr=list(range(1,101))
print("****WELCOME TO THE NUMBER GUESSING GAME****")
print("Im Thinking of the Number between 1 to 100")
choice=random.choice(arr)
def easy():
    jk=10
    for i in range(0,10):
        print("You have",jk,"chances")
        guess=int(input("Make a Guess: "))
        if(guess>choice):
            print("too HIGH")
            jk-=1
        elif(guess==choice):
            print("YOU WON !!!")
            break
        else:
            print("too LOW")
            jk-=1
    print("YOU LOSEE !!!")
    print("The Correct answer was",choice)
def hard():
    jk=5
    for i in range(0,5):
            print("You have",jk,"chances")
            guess=int(input("Make a Guess: "))
            if(guess>choice):
                print("too HIGH")
                jk-=1
            elif(guess==choice):
                print("YOU WON !!!")
                break
            else:
                print("too LOW")
                jk-=1
    print("YOU LOSEE !!!")
    print("The Correct answer was",choice)
hk=input("Choose difficulty level(easy/hard): ")
if(hk=="easy"):
    easy()
else:
    hard()
