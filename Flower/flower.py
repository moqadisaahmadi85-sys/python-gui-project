import turtle
turtle.colormode(255)
t=turtle.Turtle()
t.speed(0)
t.pensize(3)
gold=(255,215,0)
for i in range(11):
    t.color(gold)
    t.begin_fill()
    t.circle(100,60)
    t.left(120)
    t.circle(100,60)
    t.end_fill()

    t.right(10)
turtle.done()