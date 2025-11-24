import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move,"Up")

speed = 0.1
counter = 0
carList = []
game_is_on = True
while game_is_on:
    time.sleep(speed)
    screen.update()
    counter += 1
    if counter % 6 == 0:
        car = CarManager()
        carList.append(car)
    for car in carList:
        car.move()
        if car.distance(player) < 20:
            scoreboard.game_over()
            game_is_on = False
    if player.win():
        scoreboard.score += 1
        scoreboard.update_scoreboard()
        player.reset()
        speed /= 2

screen.exitonclick()
