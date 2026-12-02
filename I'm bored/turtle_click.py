import turtle
import random

screen = turtle.Screen()

def breakLoop(x,y):
    return True

def move(x,y):

    arrow = turtle.Turtle()
    angle = turtle.towards(x,y)
    arrow.setheading(angle)
    arrow.speed(5)
    arrow.fd(random.randint(1,300))



screen.onscreenclick(move)
turtle.done()
