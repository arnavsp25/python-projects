from turtle import Turtle,Screen
t=Turtle()
screen=Screen()
def move():
    t.forward(10)
def back():
    t.backward(10)
def right_d():
    t.right(30)
def left_d():
    t.left(30)
def circle():
    t.circle(100)
screen.listen()
screen.onkey(key="space",fun=move)
screen.onkey(key="b",fun=back)
screen.onkey(key="r",fun=right_d)
screen.onkey(key="l",fun=left_d)
screen.onkey(key="c",fun=circle)
screen.exitonclick()