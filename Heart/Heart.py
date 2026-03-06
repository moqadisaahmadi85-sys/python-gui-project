import  turtle
t=turtle.Turtle()
t.pensize(3)
t.color("green")
t.speed(3)
t.begin_fill()
t.fillcolor("red")
t.left(140)
t.forward(120)
for _ in range(200):
    t.right(1)
    t.forward(1)
t.left(120)
for _ in range(200):
    t.right(1)
    t.forward(1)
t.forward(120)
t.end_fill()
turtle.done()