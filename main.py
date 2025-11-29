from turtle import Screen
from scoreboard import ScoreBoard
import player
from car_management import CarManager
from player import Player
import time
my_screen = Screen()
my_screen.setup(width=600, height=600)
my_screen.tracer(0)
my_screen.bgcolor("white")
my_screen.listen()
car_manager = CarManager()
my_player = Player()
scoreboard = ScoreBoard()

my_screen.onkeypress(fun=my_player.move, key="Up")

game_on = True
while game_on:
    time.sleep(car_manager.car_speed)
    my_screen.update()
    car_manager.create_car()
    car_manager.move()

    # detect collision of player with cars
    for vehicle in car_manager.all_cars:
        if vehicle.distance(my_player) < 20:
            scoreboard.game_over_text()
            game_on = False

    if player.FINISHING_LINE < my_player.ycor():
        my_player.return_to_starting_point()
        car_manager.change_car_speed()
        scoreboard.change_level()
        scoreboard.display_level()


my_screen.exitonclick()
