import turtle as t
import random

timmy = t.Turtle()
timmy.shape("triangle")
timmy.speed("fastest")
t.colormode(255)

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)

def draw_square(turtle, size, brush_size):
    for _ in range(4):
        turtle.width(brush_size)
        turtle.forward(size)
        turtle.right(90)

def dashed_line(turtle, length, dash_length):
    for _ in range(length // (2 * dash_length)):
        turtle.forward(dash_length)
        turtle.penup()
        turtle.forward(dash_length)
        turtle.pendown()

def figures(turtle, sides, size):
    for i in range(sides):
        timmy.forward(size)
        timmy.right(360/sides)


def random_walk(turtle, steps, brush_size, forward_distance):
    for _ in range(steps):
        degrees = [0, 90, 180, 270]
        timmy.width(random.randint(1, brush_size))
        timmy.pencolor(random_color())
        timmy.setheading(random.choice(degrees))
        timmy.forward(forward_distance)

def random_circle(turtle, gap, radius, brush_size):
    for _ in range(360 // gap):
        timmy.width(random.randint(1, brush_size))
        timmy.pencolor(random_color())
        timmy.circle(radius)
        timmy.setheading(timmy.heading() + gap)

random_circle(timmy, 3, 100, 2)



screen = t.Screen()
screen.title("My Turtle Program")
screen.exitonclick()