import turtle
import random

class AnhHung(turtle.Turtle):
    def __init__(self):
        turtle.Turtle.__init__(self)
        self.penup()
        self.speed(0)
        self.shape("turtle")
        self.color("white")
        self.speed = 10
        self.direction = "stop"

    def move(self):
        self.forward(self.speed)
        if self.xcor() > 290:
            self.setx(290)
            self.right(60)
        if self.xcor() < -290:
            self.setx(-290)
            self.right(60)
        if self.ycor() > 290:
            self.sety(290)
            self.right(60)
        if self.ycor() < -290:
            self.sety(-290)
            self.right(60)



    def turnleft(self):
        self.left(30)


    def turnright(self):
        self.right(30)

    def decelerate(self):
        self.speed -= 1


    def accelerate(self):
        self.speed += 1


class QuaiVat(turtle.Turtle):
    def __init__(self):

        turtle.Turtle.__init__(self)
        self.penup()
        self.speed(0)
        self.shape("turtle")
        self.color("blue")
        self.speed = 10
        self.direction = "stop"

    def move(self):
        self.forward(self.speed)
        if self.xcor() > 290:
            self.setx(290)
            self.right(60)
        if self.xcor() < -290:
            self.setx(-290)
            self.right(60)
        if self.ycor() > 290:
            self.sety(290)
            self.right(60)
        if self.ycor() < -290:
            self.sety(-290)
            self.right(60)

    def jump(self):
        self.goto(random.randint(-250, 250),random.randint(-250,250))
        self.setheading(random.randint(0,360))


wn = turtle.Screen()
wn.bgcolor("black")
wn.title("Game Anh Hùng vs Quái Vật")
wn.setup(600, 600)
wn.tracer(0)


player = AnhHung()
monster = QuaiVat()


wn.listen()
wn.onkey(player.turnleft, "Left")
wn.onkey(player.turnright, "Right")
wn.onkey(player.accelerate, "Up")
wn.onkey(player.decelerate, "Down")
wn.onkey(monster.jump, "space")

while True:
    wn.update()

    player.move()
    monster.move()
    # check collision

wn.exitonclick()

    


 
 
