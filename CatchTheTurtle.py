import turtle
import random

# Ayarlar
game_duration = 30  # saniye

# Ekran kurulumu
screen = turtle.Screen()
screen.bgcolor("light blue")
screen.title("Catch The Turtle")

# Turtle (hedef)
t = turtle.Turtle()
t.shape("turtle")
t.color("green")
t.penup()
t.hideturtle()

# Skor turtle
score = 0
score_writer = turtle.Turtle()
score_writer.hideturtle()
score_writer.penup()
score_writer.goto(-350, 300)

# Zaman turtle
time_left = game_duration
timer_writer = turtle.Turtle()
timer_writer.hideturtle()
timer_writer.penup()
timer_writer.goto(250, 300)

# Game Over turtle
game_over_writer = turtle.Turtle()
game_over_writer.hideturtle()
game_over_writer.penup()

# Fonksiyonlar
def update_score():
    score_writer.clear()
    score_writer.write(f"Score: {score}", font=("Arial", 16, "bold"))

def update_timer():
    global time_left
    timer_writer.clear()
    if time_left > 0:
        timer_writer.write(f"Time: {time_left}", font=("Arial", 16, "bold"))
        time_left -= 1
        screen.ontimer(update_timer, 1000)
    else:
        end_game()

def move_turtle():
    if time_left > 0:
        t.hideturtle()
        x = random.randint(-200, 200)
        y = random.randint(-200, 200)
        t.goto(x, y)
        t.showturtle()
        screen.ontimer(move_turtle, 500)

def on_turtle_click(x, y):
    global score
    if time_left > 0:
        score += 1
        update_score()
        t.hideturtle()
        new_x = random.randint(-200, 200)
        new_y = random.randint(-200, 200)
        t.goto(new_x, new_y)
        t.showturtle()

def end_game():
    t.hideturtle()
    game_over_writer.goto(0, 0)
    game_over_writer.write("GAME OVER", align="center", font=("Arial", 24, "bold"))

# Bağlantılar
t.onclick(on_turtle_click)

# Başlat
update_score()
update_timer()
move_turtle()

screen.mainloop()