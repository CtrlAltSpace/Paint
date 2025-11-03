from turtle import *

# Setup turtle
t = Turtle()
screen = Screen()
t.shape("circle")
t.color("black")
t.width(3)
t.speed(100)
t.pendown()

def draw(x, y):
    t.goto(x, y)

def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

# Color functions (shortened for brevity)
def col1(): t.color("black")
def col2(): t.color("grey")
def col3(): t.color("blue")
def col4(): t.color("red")
def col5(): t.color("yellow")
def col6(): t.color("green")
def col7(): t.color("orange")
def col8(): t.color("purple")

# Movement functions
def moveleft(): t.goto(t.xcor() - 5, t.ycor())
def moveright(): t.goto(t.xcor() + 5, t.ycor())
def moveup(): t.goto(t.xcor(), t.ycor() + 5)
def movedown(): t.goto(t.xcor(), t.ycor() - 5)

# Fill functions
def fill_start(): t.begin_fill()
def fill_end(): t.end_fill()

# Text handling
def start_writing():
    global writing_mode, current_text
    if not writing_mode:
        writing_mode = True
        current_text = ""
        screen.title("WRITING MODE - Type your text then press Enter")

def handle_key_press(key):
    global writing_mode, current_text
    if writing_mode:
        if key == "Return":  # Enter key
            t.write(current_text, font=("Arial", 12, "normal"))
            writing_mode = False
            screen.title("Turtle Graphics")
        elif key == "BackSpace":  # Backspace
            current_text = current_text[:-1]
        else:
            current_text += key

# Setup event listeners
screen.onclick(move)
screen.listen()
screen.onkey(col1, "1")
screen.onkey(col2, "2")
screen.onkey(col3, "3")
screen.onkey(col4, "4")
screen.onkey(col5, "5")
screen.onkey(col6, "6")
screen.onkey(col7, "7")
screen.onkey(col8, "8")
screen.onkey(moveleft, "a")
screen.onkey(moveright, "d")
screen.onkey(moveup, "w")
screen.onkey(movedown, "s")
screen.onkey(fill_start, "q")
screen.onkey(fill_end, "e")

t.ondrag(draw)
done()