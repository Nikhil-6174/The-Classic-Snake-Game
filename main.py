from turtle import Screen
from snake import Snake
from food import Food 
from score_board import Scoreboard
import time

screen = Screen()
screen.setup(width = 600, height = 600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
refree = Scoreboard()
screen.listen()

screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")


Game_on = True

while Game_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    
    if snake.head.distance(food) < 15:
        food.update()
        refree.update()
        snake.grow()

    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        refree.The_End()
        Game_on = False
        print("You have hit the wall !") 
    
    for p in snake.segments[1:]:
        if snake.head.distance(p) < 10:
            print("You eat yourself !")
            refree.The_End()
            Game_on = False     
           
screen.exitonclick()