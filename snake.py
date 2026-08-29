from turtle import Turtle

STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0


class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
        self.second = self.segments[1]

    def create_snake(self):
        for pos in STARTING_POSITIONS:
            self.add_segment(pos)

    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.head.forward(MOVE_DISTANCE)

    def up(self):
        if abs(self.head.xcor() - self.second.xcor()) > 15:
            self.head.setheading(UP)

    def down(self):
        if abs(self.head.xcor() - self.second.xcor()) > 15:
            self.head.setheading(DOWN)

    def left(self):
        if abs(self.head.ycor() - self.second.ycor()) > 15:
            self.head.setheading(LEFT)

    def right(self):
        if abs(self.head.ycor() - self.second.ycor()) > 15:
            self.head.setheading(RIGHT)

    def reset(self):
        for seg in self.segments:
            seg.goto(1000, 1000)
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]

    def add_segment(self, position):
        # Create a turtle head
        head = Turtle(shape="square")
        head.color("white")

        # Move pen up
        head.penup()

        # Move the square left by 20 pixels
        head.goto(position)

        # Add to segments list
        self.segments.append(head)

    def extend(self):
        self.add_segment(self.segments[-1].position())
