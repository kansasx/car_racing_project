from turtle import Turtle
FINISHING_LINE = 280


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("red")
        self.penup()
        self.setheading(90)
        self.return_to_starting_point()

    def move(self):
        self.forward(10)

    def return_to_starting_point(self):
        self.goto(x=0, y=-280)


