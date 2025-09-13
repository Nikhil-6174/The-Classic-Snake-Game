from turtle import Turtle, Screen
screen = Screen()

class Snake:

    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
        self.head.color("red")

    def constructor(self):
        segment = Turtle(shape = "square")
        segment.color("white")
        segment.up()
        self.segments.append(segment)

    def create_snake(self):
        for x in range(3):
            self.constructor()
            self.segments[x].goto(-20*x,0)
            
    def grow(self):
        self.constructor()
        self.segments[-1].goto(self.segments[-2].xcor(),self.segments[-2].ycor())

    def move(self):
        for x in range(len(self.segments)-1,0,-1):
            x_new = self.segments[x-1].xcor()
            y_new = self.segments[x-1].ycor()
            self.segments[x].goto(x_new,y_new)
        self.head.fd(20)

    def left(self):
        self.head.left(90)
    
    def right(self):
        self.head.right(90)

    










