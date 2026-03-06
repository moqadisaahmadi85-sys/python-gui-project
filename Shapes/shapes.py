import turtle
t=turtle.Turtle()
# for i in range(36):
#     for _ in range(4):
#         t.forward(100)
#         t.right(90)
#     t.right(10)
#
# turtle.done()

# for i in range(4):
#     t.forward(100)
#     t.left(90)
# turtle.done()

t.pensize(6)
colors=["red","blue","green","orange","purple","pink","dark","brown","black"]

for i in range(10):
    t.color(colors[i])

    for _ in range(3):
        t.forward(150)
        t.left(120)
    t.right(40)


turtle.done()
