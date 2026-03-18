from turtle import Turtle



class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color('white')
        self.penup()
        self.hideturtle()
        self.score = 0
        self.lives = 5
        self.write_score()

    def write_score(self):
        self.clear()
        self.goto(0, 180)
        self.write(f"Score: {self.score} Lives: {self.lives}", align='center', font=('Courier', 20, 'normal'))

    def adjust_score(self, event):
        if event == 'miss':
            self.lives -= 1
        elif event == 'hit_block':
            self.score += 10
        self.write_score()


