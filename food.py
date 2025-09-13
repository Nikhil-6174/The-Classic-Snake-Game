from turtle import Turtle
import random

class Food(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.up()
        self.shapesize(stretch_len=0.5,stretch_wid = 0.5)
        self.color("blue")
        self.speed("fastest")
        self.update()

    def update(self):
        rand_x = random.randint(-275,275)
        rand_y = random.randint(-275,275)
        self.goto(rand_x,rand_y)