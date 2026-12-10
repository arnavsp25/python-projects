import random
word_list=["aadrak","baboon","hehu"]
chosen=random.choice(word_list)
print(chosen)
for m in chosen:
    print("_",end="")
print("")
correct=[]
for t in range(5):
    guess=input("enter ur guess : ").lower()
    display=""
    for n in chosen:
        if n == guess:
            display += n
            correct.append(n)
        elif n in correct:
            display += n
        else:
            display += "_"
    print(display)
    display=display
    if "_" not in display:
        print("u winn!!")
        break
print("game over")

    


