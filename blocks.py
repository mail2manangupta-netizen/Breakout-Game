from turtle import Turtle
from random import choice

COLORS = [
    "white", "red", "green", "blue", "yellow", "cyan", "magenta",
    "gray", "light gray", "dark gray",

    "orange", "gold", "pink", "hot pink", "deep pink", "salmon", "coral",
    "tomato", "firebrick", "maroon",

    "lime", "lime green", "forest green", "olive", "dark green", "spring green",

    "sky blue", "light blue", "deep sky blue", "dodger blue", "navy",
    "midnight blue", "steel blue", "royal blue",

    "purple", "violet", "plum", "orchid", "indigo", "blue violet",

    "brown", "saddle brown", "chocolate", "peru", "tan", "beige", "khaki",

    "turquoise", "teal", "aqua", "aquamarine",

    "lavender", "thistle", "ivory", "snow", "honeydew", "mint cream",

    "crimson", "dark red", "light coral", "indian red"
]

class Blocks(Turtle):

    def __init__(self, cor):
        super().__init__()
        self.shape('square')
        self.setpos(cor)
        self.shapesize(stretch_wid=2.5, stretch_len=8)
        self.color(choice(COLORS))
        self.penup()