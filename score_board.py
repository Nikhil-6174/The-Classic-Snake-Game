from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 15, "normal")


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.shapesize(stretch_len=0.01,stretch_wid = 0.01)
        self.up()
        self.score = 0
        self.goto(0,275)
        self.display()

    def display(self):
        self.write(f"Score = {self.score}", move=False, align= ALIGNMENT, font= FONT)
        
    def update(self):
        self.clear()
        self.score += 1
        self.display()
    
    def The_End(self):
        self.goto(0,0)
        self.write(f"Game Over!", move=False, align= ALIGNMENT, font= FONT)