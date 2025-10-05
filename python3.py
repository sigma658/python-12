import turtle as t
import random


screen = t.Screen()
screen.setup(width=700, height=700)
screen.bgcolor("black")
screen.title("SIGMA snake")
screen.tracer(0)


score = 0
lives = 3
segments = []


snake = t.Turtle("square")
snake.color("white")
snake.penup()
snake.goto(0, 0)
snake.direction = "stop"


food = t.Turtle("circle")
food.color("red")
food.penup()
food.goto(100, 0)


sigma = t.Turtle()
sigma.hideturtle()
sigma.penup()
sigma.color("white")
sigma.pensize(5)
sigma.speed(0)

def ve_khung():
    sigma.clear()



    sigma.goto(-300, 300)
    sigma.pendown()
    sigma.goto(300, 300)
    sigma.goto(300, 250)
    sigma.goto(-300, 250)
    sigma.goto(-300, 300)
    sigma.penup()

    sigma.goto(0, 265)
    sigma.write(f"SCORE: {score}   |   LIVES: {lives}", align="center", font=("Arial", 20, "bold"))

ve_khung()
def go_up():
    if snake.direction != "down":
        snake.direction = "up"
def go_down():
    if snake.direction != "up":
        snake.direction = "down"
def go_left():
    if snake.direction != "right":
        snake.direction = "left"
def go_right():
    if snake.direction != "left":
        snake.direction = "right"

screen.listen()
screen.onkeypress(go_up, "w")
screen.onkeypress(go_down, "s")
screen.onkeypress(go_left, "a")
screen.onkeypress(go_right, "d")


def reset_snake():
    global lives, score
    for seg in segments:
        seg.goto(1000, 1000)
    segments.clear()
    snake.goto(0, 0)
    snake.direction = "stop"
    lives -= 1
    ve_khung()
    if lives == 0:
        sigma.goto(0, 0)
        sigma.write("GAME OVER", align="center", font=("Arial", 40, "bold"))
        return False
    return True


def game_loop():
    global score


    x, y = snake.xcor(), snake.ycor()
    if snake.direction == "up":
        snake.sety(y + 20)
    elif snake.direction == "down":
        snake.sety(y - 20)
    elif snake.direction == "left":
        snake.setx(x - 20)
    elif snake.direction == "right":
        snake.setx(x + 20)


    if abs(snake.xcor()) > 330 or abs(snake.ycor()) > 330:
        if not reset_snake():
            return


    for seg in segments:
        if seg.distance(snake) < 20:
            if not reset_snake():
                return

    # diem va than ran va qua tao sang 1 cho random
    if snake.distance(food) < 20:
        food.goto(random.randint(-320, 320), random.randint(-240, 240))
        new_seg = t.Turtle("square")
        new_seg.color("white")
        new_seg.penup()
        segments.append(new_seg)
        score += 1
        ve_khung()


    for i in range(len(segments)-1, 0, -1):
        segments[i].goto(segments[i-1].pos())
    if segments:
        segments[0].goto(snake.pos())

    screen.update()
    screen.ontimer(game_loop, 100)

game_loop()
screen.mainloop()
