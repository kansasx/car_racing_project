from turtle import Turtle
import random


class TruckManager(Turtle):
    def __init__(self):
        super().__init__()
        self.car_list = []
        self.color('black')
        self.penup()
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=2)
        new_y = random.randint(-250, 250)
        self.goto(x=300, y=new_y)

    def make_car(self):
        truck = TruckManager()
        self.car_list.append(truck)

    def move(self):
        for car in self.car_list:
            car.backward(5)
