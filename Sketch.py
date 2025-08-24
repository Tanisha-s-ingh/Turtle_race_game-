import turtle
from turtle import Turtle, Screen


tim = turtle.Turtle()
screen = turtle.Screen()
def moves_forward():
    tim.forward(10)

def moves_backwards():
    tim.backward(10)

def moves_counterclockwise():
    new_heading = tim.heading() + 10
    tim.setheading(new_heading)


def moves_clockwise():
    new_heading = tim.heading() - 10
    tim.setheading(new_heading)


def clear_drawing():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

screen.listen()
screen.onkey(key="w", fun =moves_forward)

screen.onkey(key="s", fun =moves_backwards)

screen.onkey(key="a", fun =moves_counterclockwise)

screen.onkey(key="d", fun =moves_clockwise)

screen.onkey(key="c" , fun = clear_drawing)

screen.exitonclick()
