import turtle

player = turtle.Turtle()
screen = turtle.Screen()

def move(x,y):
    player.fd(10)

while True:
    screen.onscreenclick(move)

