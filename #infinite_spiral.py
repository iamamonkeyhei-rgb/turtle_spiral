#infinite_spiral

import turtle

wn = turtle.Screen()
wn.bgcolor("light Blue")
wn.title("Turtle")

t = turtle.Turtle()
s = 0

while True:
    for i in range(4):
        t.forward(s+1)
        t.left(120)
        s -=5
    s+=1