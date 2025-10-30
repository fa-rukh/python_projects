import turtle

wn = turtle.Screen()
wn.setup(600, 600)
wn.title("Click test")
wn.bgcolor("light green")

# Play button as a visible turtle
play_btn = turtle.Turtle()
play_btn.shape("square")
play_btn.color("blue")
play_btn.shapesize(stretch_wid=2, stretch_len=6)
play_btn.penup()
play_btn.goto(0, 0)
play_btn.showturtle()

# Label text
label = turtle.Turtle()
label.hideturtle()
label.color("white")
label.penup()
label.goto(0, -10)
label.write("PLAY", align="center", font=("Courier", 18, "bold"))

def start_game(x, y):
    print("Play button clicked!")  # should appear in console

# Attach click event
play_btn.onclick(start_game)

wn.mainloop()

