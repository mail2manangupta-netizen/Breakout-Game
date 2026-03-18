from turtle import Turtle
class Paddle(Turtle):

    def __init__(self, cor):
        super().__init__()
        self.shape('square')
        self.setpos(cor)
        self.shapesize(stretch_wid=1, stretch_len=10)
        self.color('white')
        self.penup()

    def go_right(self):
        new_x = self.xcor() + 20
        self.goto(new_x, self.ycor())

    def go_left(self):
        new_x = self.xcor() - 20
        self.goto(new_x, self.ycor())