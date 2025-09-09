import turtle
from turtle import *
t = Turtle()
t.shape('turtle')

def message(input):
    print(input)
message("Hello Class")

def square(x):
    t.forward(x)
    t.left(90)
    t.forward(x)
    t.left(90)
    t.forward(x)
    t.left(90)
    t.forward(x)
    t.left(90)
square(200)

t.right(100)

def equal(x):
    t.forward(x)
    t.left(120)
    t.forward (x)
    t.left(120)
    t.forward(x)
equal(200)

t.left (45)

def right():
    t.forward(100)
    t.left (90)
    t.forward (100)
    t.left (135)
    t.forward(142)
right()

def rectangle ():
    t.forward(125)
    t.left(90)
    t.forward(100)
    t.left(90)
    t.forward(125)
    t.left(90)
    t.forward(100)
rectangle()

equal(90)

def square_loop():
    square(200)
    t.left(5)

def square_nine():
    square_loop()
    square_loop()
    square_loop()
    square_loop()
    square_loop()
    square_loop()
    square_loop()
    square_loop()
    square_loop()

square_nine()
square_nine()
square_nine()
square_nine()
square_nine()
square_nine()
square_nine()
square_nine()

turtle.done()