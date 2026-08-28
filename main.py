# Import functions
from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Score
import time
from PIL import Image

# Create a screen
screen = Screen()

# Open the original image using Pillow
original_image = Image.open("grassBG.png")

# Resize the image to your desired dimensions (width, height) in pixels
new_width = 720
new_height = 720
resized_image = original_image.resize((new_width, new_height))

# Save it as a temporary GIF (Turtle works best natively with GIFs)
resized_image.save("resized_grass.gif")

# Set width and height
screen.setup(width=600, height=600)

# Set background color
screen.bgpic("resized_grass.gif")

# Create a title screen
screen.title("Snake Game")

# Turn off tracer
screen.tracer(0)

# Call snake class
snake = Snake()
food = Food()
score = Score()

# Set keys
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

# Boolean flag
game_is_on = True

# While game is running
while game_is_on:
    # Update the screen
    screen.update()

    # Add a small delay
    time.sleep(0.1)

    # Call Snake move
    snake.move()

    # Detect collision with food
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        score.increase_score()

    # Detect collision with wall
    if (snake.head.xcor() > 280 or
            snake.head.xcor() < -280 or
            snake.head.ycor() > 280 or
            snake.head.ycor() < -280):
        score.game_over()
        game_is_on = False

    # Detect collision with tail
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            # Trigger game over
            game_is_on = False
            score.game_over()

# Exit game on click
screen.exitonclick()
