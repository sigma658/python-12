import turtle as t

screen = t.Screen()

screen.title("Lesson 6: Turtle Graphcs")
screen.bgcolor("#b4e022")

tu = t.Turtle()
# # tu.shape("classic")
# # tu.shape("triangle")
# # tu.shape("arrow")
# # tu.shape("circle")
tu.shape("turtle")

for i in range (0,360):
    tu.forward(1)
    tu.left(1)
    tu.speed(10)

t.done()