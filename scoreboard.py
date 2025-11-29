from turtle import Turtle


class ScoreBoard(Turtle):
    def __init__(self):
        self.level = 1
        super().__init__()
        self.hideturtle()
        self.penup()
        self.goto(250, 270)
        self.display_level()

    def change_level(self):
        self.level += 1

    def display_level(self):
        self.clear()
        self.write(f'Level:{self.level}', font=('Arial', 10, "normal"))

    def game_over_text(self):
        self.goto(x=0, y=0)
        self.write("Game Over", align="center", font=('Arial', 24, "normal"))
