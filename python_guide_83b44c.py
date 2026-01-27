# Fractal Generation using Recursion and Turtle Graphics

# Learning Objective:
# This tutorial will teach you how to create visually complex fractal patterns
# by leveraging the power of recursion and the basic drawing capabilities of
# Python's turtle module. We will focus on the concept of self-similarity,
# a key characteristic of fractals, and how to implement it through
# recursive functions.

# --- Setup ---
# We'll use the 'turtle' module for drawing.
# It's a simple and intuitive way to draw graphics in Python.
import turtle

# Get the screen object to control the window.
screen = turtle.Screen()
# Set the background color of the drawing window.
screen.bgcolor("black")

# Create a turtle object, which is our drawing pen.
# We'll call it 'pen' for clarity.
pen = turtle.Turtle()
# Set the drawing speed. '0' is the fastest, '1' is slowest, '10' is fast.
# For complex fractals, a faster speed is usually preferred.
pen.speed(0)
# Hide the turtle icon while drawing for a cleaner look.
pen.hideturtle()
# Set the color of the lines.
pen.pencolor("cyan")
# Set the width of the drawing line.
pen.pensize(2)

# --- Recursive Fractal Function ---

def draw_fractal(t, order, size, angle):
    """
    Recursively draws a fractal pattern.

    Args:
        t (turtle.Turtle): The turtle object used for drawing.
        order (int): The current recursion depth (or iteration level).
                     Higher order means more detail.
        size (float): The length of the current line segment.
        angle (float): The angle to turn at each branch point.
    """
    # Base Case:
    # This is the stopping condition for our recursion.
    # When the order reaches 0, we simply draw a line segment of the given size.
    # This prevents infinite recursion and defines the smallest element of the fractal.
    if order == 0:
        t.forward(size)
        return

    # Recursive Step:
    # If the order is greater than 0, we divide the current drawing task
    # into smaller, similar sub-tasks. This is the core of fractal generation.

    # 1. Draw the first branch:
    # We recursively call draw_fractal with a reduced order (order - 1),
    # a smaller size (size / 2), and the same angle.
    # This makes the sub-fractal smaller, creating self-similarity.
    draw_fractal(t, order - 1, size / 2, angle)

    # 2. Turn left:
    # After drawing the first branch, we turn the turtle to prepare for the next branch.
    t.left(angle)

    # 3. Draw the second branch:
    # We recursively call draw_fractal again for the second branch.
    # It's identical to the first branch's recursive call.
    draw_fractal(t, order - 1, size / 2, angle)

    # 4. Turn right:
    # After drawing the second branch, we need to return the turtle to its
    # original orientation before this 'draw_fractal' call.
    # This is crucial for building complex structures correctly.
    # We turn right by 'angle' to undo the previous left turn and then
    # turn right again by 'angle' to align with the original direction of the parent branch.
    # This effectively positions the turtle for drawing the next part of the larger structure.
    t.right(angle)
    # To ensure the turtle is facing the original direction for subsequent calls at this level:
    t.right(angle)

    # 5. Draw the third branch (optional, for more complex fractals):
    # Some fractals have more than two branches. For this simple example,
    # we will draw a third branch.
    draw_fractal(t, order - 1, size / 2, angle)

    # 6. Turn left to reset orientation:
    # We turn left by 'angle' to reset the turtle's orientation after drawing the third branch,
    # ensuring it's back to the state it was in before this call to 'draw_fractal'.
    t.left(angle)
    # To make sure it's exactly back to the original orientation of this segment:
    t.left(angle)


# --- Example Usage ---

# Let's define the parameters for our fractal.
# 'fractal_order': How many times we want to apply the recursive rule.
#                  Higher order means more detail and complexity.
fractal_order = 4  # Try changing this value (e.g., 3, 5)

# 'line_length': The initial size of the main line segment.
line_length = 150 # The starting length of our fractal.

# 'branch_angle': The angle at which each sub-branch splits off.
branch_angle = 60 # The angle of divergence for each branching point.

# Positioning the turtle for drawing.
# We start at the bottom center of the screen.
pen.penup()       # Lift the pen so we don't draw while moving.
pen.goto(0, -200) # Move to a specific coordinate.
pen.pendown()     # Put the pen down to start drawing.
pen.setheading(90) # Point the turtle upwards (0 is East, 90 is North).

# Initiate the fractal drawing process.
# We call our recursive function with the initial parameters.
# The turtle 'pen', the desired 'fractal_order', the initial 'line_length',
# and the 'branch_angle' are passed as arguments.
draw_fractal(pen, fractal_order, line_length, branch_angle)

# Keep the drawing window open until it's manually closed.
screen.mainloop()
# This command is essential to prevent the window from closing immediately after drawing.