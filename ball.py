from turtle import Turtle

class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.speed("fastest")
        self.x_move = 2
        self.y_move = 2
        self.move_speed = 0.05
        self.prev_x = 0
        self.prev_y = 0

    def move(self):
        self.prev_x = self.xcor()
        self.prev_y = self.ycor()

        self.goto(self.xcor() + self.x_move,
                  self.ycor() + self.y_move)

    def bounce_y(self):
        self.y_move *= -1
        self.move()

    def bounce_x(self):
        self.x_move *= -1
        self.move()

    def bounce_on_paddle(self, paddle):
        self.bounce_y()
        self.move()

        offset = self.xcor() - paddle.xcor()
        if offset > 0:
            self.x_move = abs(self.x_move)  # push right
        else:
            self.x_move = -abs(self.x_move) # push left

    def nr_reset(self, paddle):
        self.goto(paddle.xcor(), -220)
        self.x_move = 2
        self.y_move = 2
        self.showturtle()