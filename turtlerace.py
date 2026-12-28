import random
from turtle import Turtle,Screen
s=Screen()
s.setup(width=500,height=400)
user_choice=s.textinput(title="Make your Bet",prompt="which color turtle would winn the race??")
x=-220
y=-100
c=['red','blue','green','orange','yellow','black']
is_race= False
all_turtle=[]
r=random.sample(c,6)
for i in r:
    t=Turtle("turtle")
    t.color(i)
    t.penup()
    t.goto(x,y)
    y+=50
    all_turtle.append(t)
if user_choice:
    is_race=True
while is_race:
    for t in all_turtle:
        if t.xcor() > 230:
            is_race= False
            wincolor=t.pencolor()
            if user_choice==wincolor:
                print("you won!!!",wincolor,"wins the race")
            else:
                print("you lose!!!",wincolor,"wins the race")
            break
        dist=random.randint(0,10)
        t.forward(dist)

s.exitonclick()