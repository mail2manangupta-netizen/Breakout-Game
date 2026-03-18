from turtle import Screen
from paddle import Paddle
from ball import Ball
from score import Scoreboard
from blocks import Blocks
import time

screen = Screen()
screen.setup(height=600, width=1200)
screen.bgcolor('black')
screen.title('Breakout')
screen.tracer(0)

blocks = []

for row in range(5):
    for col in range(10):
        x = -520 + col * 150
        y = 100 - row * 40
        blocks.append(Blocks((x, y)))

paddle = Paddle((0, -250))
ball = Ball()
score = Scoreboard()
ball.nr_reset(paddle)

screen.listen()
screen.onkeypress(paddle.go_left, 'Left')
screen.onkeypress(paddle.go_right, 'Right')

game_is_on = True
while game_is_on:
    if len(blocks) == 0:
        score.clear()
        score.write("YOU WIN!", align="center", font=("Courier", 30, "bold"))
        game_is_on = False
    elif score.lives == 0:
        score.clear()
        score.write("You Lose😞😞 Better luck next time", align="center", font=("Courier", 30, "bold"))
        game_is_on = False

    time.sleep(0.01)
    screen.update()
    ball.move()

    # Walls
    if ball.ycor() > 280:
        ball.sety(280)
        ball.bounce_y()

    if ball.xcor() > 580:
        ball.setx(580)
        ball.bounce_x()

    if ball.xcor() < -580:
        ball.setx(-580)
        ball.bounce_x()

    # Paddle
    if ball.ycor() < -240 and ball.y_move < 0 and abs(ball.xcor() - paddle.xcor()) < 60:
        ball.bounce_on_paddle(paddle)
        ball.sety(-240)

    # Miss
    if ball.ycor() < -300:
        ball.hideturtle()
        score.adjust_score('miss')
        time.sleep(0.5)
        ball.nr_reset(paddle)

    for block in blocks[:]:
        if abs(ball.xcor() - block.xcor()) < 60 and abs(ball.ycor() - block.ycor()) < 20:

            if ball.prev_y > block.ycor():
                ball.y_move = abs(ball.y_move)

            elif ball.prev_y < block.ycor():
                ball.y_move = -abs(ball.y_move)

            if ball.prev_x > block.xcor():
                ball.x_move = abs(ball.x_move)
            elif ball.prev_x < block.xcor():
                ball.x_move = -abs(ball.x_move)

            ball.goto(ball.prev_x, ball.prev_y)

            block.hideturtle()
            blocks.remove(block)
            score.adjust_score('hit_block')
            break

screen.exitonclick()
