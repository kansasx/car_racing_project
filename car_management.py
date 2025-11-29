from turtle import Turtle
import turtle as t
import random
t.colormode(255)
colour_list = [(234, 246, 239), (235, 240, 247), (196, 153, 117), (139, 71, 89), (145, 81, 69), (61, 97, 127),
               (225, 215, 109), (136, 165, 184), (187, 145, 159), (34, 20, 15), (20, 26, 41), (133, 176, 148),
               (191, 93, 81), (45, 24, 33), (54, 123, 94), (186, 88, 104), (15, 25, 19), (83, 156, 112),
               (223, 172, 184), (227, 175, 167), (103, 44, 60), (50, 56, 94), (168, 207, 185), (167, 158, 66),
               (60, 155, 174), (111, 122, 155), (97, 49, 44), (178, 188, 214)]


class CarManager:
    def __init__(self):
        self.all_cars = []
        self.car_speed = 0.1

    def create_car(self):
        number = random.randint(1, 8)
        if number == 1:
            car = Turtle()
            car.shape("square")
            car.penup()
            car.shapesize(stretch_wid=1, stretch_len=2)
            car.goto(x=300, y=random.randint(-250, 250))
            car.color(random.choice(colour_list))
            self.all_cars.append(car)

    def move(self):
        for car in self.all_cars:
            car.backward(5)

    def change_car_speed(self):
        self.car_speed *= 0.8
