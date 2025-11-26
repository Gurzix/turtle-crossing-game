
import random
import time
from turtle import Screen


import car_manager
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()

screen.setup(width=600, height=600)
screen.title("ŻÓŁF")
screen.tracer(0)
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()
screen.onkey(player.move, "Up")

screen.listen()


game_is_on = True


while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()
    car_manager.car_moving()

    for car in car_manager.all_cars:
        if car.distance(player) < 20:
            scoreboard.game_over()
            game_is_on = False

    if player.ycor() > 280:
        scoreboard.increase_score()
        player.setposition(0, -280)
        car_manager.speed_up()


















screen.exitonclick()