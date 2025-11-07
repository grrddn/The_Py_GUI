import random
import turtle as t
import colorgram

colors = colorgram.extract('45017807.jpg', 8)
colors = colors[2:colors.__len__()-1]

timmy = t.Turtle()
timmy.speed("fastest")
t.colormode(255)
timmy.width(5)

def dot_line():
    for i in range(25):
        timmy.dot(5, random.choice(colors).rgb)
        timmy.penup()
        timmy.forward(10)

def teleport(x, y):
    while y < 200:
        timmy.teleport(x, y)
        dot_line()
        y += 20

teleport(-200, -100)

screen = t.Screen()
screen.exitonclick()