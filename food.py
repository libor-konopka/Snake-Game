from turtle import Turtle
import random

# Class Food herits from Turtle
class Food(Turtle):

    def __init__(self):
        super().__init__()  # Initialize the parent class (Turtle)
        self.shape("circle")
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)  # Make the food smaller
        self.color("blue")
        self.penup()  # Prevent drawing when moving
        self.speed("fastest")  # Set the fastest animation speed
        self.refresh()  # Place the food at a random position

    def refresh(self):
        # Generate random x and y coordinates within the range -280 to 280
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)  # Move the food to the new random position  