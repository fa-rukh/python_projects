import turtle
import random

# -------------------
# Globals
# -------------------
delay = 0.12
score = 0
high_score = 0

# -------------------
# Window setup
# -------------------
wn = turtle.Screen()
wn.title("🐍 Snake Game by Gravity")
wn.bgcolor("light green")
wn.setup(width=600, height=600)
wn.tracer(0)

# -------------------
# Game objects
# -------------------
head = turtle.Turtle()
head.speed(0)
head.shape("circle")
head.color("red")
head.penup()
head.goto(0, 0)
head.direction = "stop"
head.hideturtle()

food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("white")
food.penup()
food.goto(0, 100)
food.hideturtle()

segments = []

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.goto(0, 260)
pen.color("black")

# -------------------
# Start screen
# -------------------
title = turtle.Turtle()
title.hideturtle()
title.penup()
title.goto(0, 100)
title.write("🐍 Welcome to Snake Game 🐍", align="center", font=("Courier", 20, "bold"))

subtitle = turtle.Turtle()
subtitle.hideturtle()
subtitle.penup()
subtitle.goto(0, 60)
subtitle.write("Click PLAY to start", align="center", font=("Courier", 16, "normal"))

play_btn = turtle.Turtle()
play_btn.shape("square")
play_btn.color("blue")
play_btn.shapesize(stretch_wid=2, stretch_len=6)
play_btn.penup()
play_btn.goto(0, 0)

play_label = turtle.Turtle()
play_label.hideturtle()
play_label.penup()
play_label.color("white")
play_label.goto(0, -10)
play_label.write("PLAY", align="center", font=("Courier", 18, "bold"))

# update once so the button appears clickable
wn.update()

# -------------------
# Restart button (persistent)
# -------------------
restart_btn = turtle.Turtle()
restart_btn.shape("circle")
restart_btn.color("white")
restart_btn.penup()
restart_btn.goto(0, -50)
restart_btn.hideturtle()

restart_label = turtle.Turtle()
restart_label.hideturtle()
restart_label.penup()
restart_label.goto(0, -60)
restart_label.color("black")

# -------------------
# Controls
# -------------------
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    elif head.direction == "down":
        head.sety(head.ycor() - 20)
    elif head.direction == "left":
        head.setx(head.xcor() - 20)
    elif head.direction == "right":
        head.setx(head.xcor() + 20)

def quit_game():
    wn.bye()

# -------------------
# Restart function
# -------------------
def restart_game(x=None, y=None):
    global score, delay
    score = 0
    delay = 0.12

    # hide & remove segments
    for s in segments:
        try:
            s.hideturtle()
            s.goto(1000, 1000)
        except Exception:
            pass
    segments.clear()

    # reset snake + food
    head.goto(0, 0)
    head.direction = "stop"
    food.goto(0, 100)

    # hide restart UI
    restart_btn.hideturtle()
    restart_label.clear()

    # show game elements and reset score display
    head.showturtle()
    food.showturtle()
    pen.clear()
    pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Courier", 24, "normal"))

    # ensure keys are bound
    wn.listen()
    wn.onkeypress(go_up, "Up")
    wn.onkeypress(go_down, "Down")
    wn.onkeypress(go_left, "Left")
    wn.onkeypress(go_right, "Right")
    wn.onkeypress(quit_game, "q")

    # start the game loop (use ontimer so UI stays responsive)
    wn.ontimer(update_game, int(delay * 1000))

# -------------------
# Game loop
# -------------------
def update_game():
    global score, delay, high_score

    wn.update()

    # Border collision
    if abs(head.xcor()) > 290 or abs(head.ycor()) > 290:
        game_over()
        return

    # Food collision
    if head.distance(food) < 20:
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        food.goto(x, y)

        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("black")
        new_segment.penup()
        new_segment.hideturtle()
        segments.append(new_segment)

        delay = max(0.05, delay * 0.97)
        score += 10
        if score > high_score:
            high_score = score

        pen.clear()
        pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Courier", 24, "normal"))

    # Move body segments
    for i in range(len(segments) - 1, 0, -1):
        x = segments[i - 1].xcor()
        y = segments[i - 1].ycor()
        segments[i].goto(x, y)

    if segments:
        segments[0].goto(head.xcor(), head.ycor())

    move()

    for s in segments:
        s.showturtle()

    # Self collision
    for s in segments:
        if s.distance(head) < 20:
            game_over()
            return

    wn.ontimer(update_game, int(delay * 1000))

# -------------------
# Game over
# -------------------
def game_over():
    # stop movement and reset head position
    head.direction = "stop"
    head.goto(0, 0)

    # show GAME OVER text
    pen.clear()
    pen.write(f"GAME OVER!\nScore: {score}  High Score: {high_score}",
              align="center", font=("Courier", 20, "bold"))

    # show the persistent restart button + text
    restart_btn.showturtle()
    restart_label.clear()
    restart_label.write("RESTART", align="center", font=("Courier", 18, "bold"))

    # (re-)bind the click handler so it's guaranteed to be active
    # restart_game accepts optional (x,y) so onclick works
    restart_btn.onclick(restart_game)
# -------------------
# Start game
# -------------------
def start_game(x=None, y=None):
    title.clear()
    subtitle.clear()
    play_label.clear()
    play_btn.hideturtle()

    head.showturtle()
    food.showturtle()
    pen.clear()
    pen.write("Score: 0  High Score: 0", align="center", font=("Courier", 24, "normal"))

    wn.listen()
    wn.onkeypress(go_up, "Up")
    wn.onkeypress(go_down, "Down")
    wn.onkeypress(go_left, "Left")
    wn.onkeypress(go_right, "Right")
    wn.onkeypress(quit_game, "q")

    wn.ontimer(update_game, int(delay * 1000))

# -------------------
# Bind buttons
# -------------------
play_btn.onclick(start_game)
restart_btn.onclick(restart_game)

wn.update()
wn.mainloop()
