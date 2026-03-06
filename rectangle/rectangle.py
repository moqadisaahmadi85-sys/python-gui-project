import turtle
t=turtle.Turtle()
t.pensize(3)
t.color("green")
t.begin_fill()
t.fillcolor("yellow")
width=200
height=100
for _ in range(2):
    t.forward(width)
    t.right(90)
    t.forward(height)
    t.right(90)
t.end_fill()
turtle.done()