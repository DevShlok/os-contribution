# Fractal Landscapes Tutorial: Recursive Terrain Generation and Visualization

# Learning Objective:
# This tutorial will teach you how to generate and visualize
# simple fractal landscapes using a recursive algorithm called
# midpoint displacement. We will use Python with the Pygame
# library to draw the landscape. This will demonstrate how
# recursion can be used to create complex, natural-looking
# patterns from simple rules.

import pygame
import random
import sys

# --- Configuration ---
WIDTH, HEIGHT = 800, 600 # Dimensions of the display window
GROUND_COLOR = (34, 139, 34) # Forest green
SKY_COLOR = (135, 206, 235) # Sky blue
LINE_COLOR = (200, 200, 200) # Light gray for the terrain lines
INITIAL_HEIGHT = HEIGHT // 2 # Starting height of the terrain
ROUGHNESS = 0.6 # Controls how jagged the terrain is (0 is smooth, >1 is very rough)

# --- Recursive Function: Midpoint Displacement ---

def midpoint_displacement(points, roughness):
    """
    Recursively subdivides a line segment and displaces its midpoint
    to create a fractal terrain line.

    Args:
        points (list): A list of (x, y) tuples representing the current line segment.
        roughness (float): A factor influencing the magnitude of displacement.
    """
    if len(points) < 2: # Base case: If we have less than 2 points, we can't subdivide further.
        return

    # Calculate the midpoint between the first two points.
    x_mid = (points[0][0] + points[1][0]) / 2
    y_mid_avg = (points[0][1] + points[1][1]) / 2

    # --- The Core of Recursion: Displacement ---
    # We introduce a random vertical displacement to the midpoint.
    # The displacement magnitude is proportional to the distance between points
    # and the roughness factor. This creates the "fractal" nature.
    displacement = random.uniform(-1, 1) * (points[1][0] - points[0][0]) * roughness

    # The new midpoint's y-coordinate.
    y_mid = y_mid_avg + displacement

    # Add the new midpoint to our list of points.
    # We insert it between the original two points.
    new_points = [points[0], (x_mid, y_mid)]

    # --- Recursive Calls ---
    # Now, we recursively call midpoint_displacement on the two new segments:
    # 1. From the start point to the new midpoint.
    midpoint_displacement([points[0], (x_mid, y_mid)], roughness)
    # 2. From the new midpoint to the end point.
    midpoint_displacement([(x_mid, y_mid), points[1]], roughness)

    # Append the generated points from the recursive calls to our main list.
    # This is where the full terrain line is built.
    # Note: The order of appending matters for drawing the line correctly.
    new_points.extend(points[1:]) # Add the original second point and subsequent ones.
    points[:] = new_points # Modify the list in-place to include all generated points.

# --- Main Execution and Visualization ---

def main():
    """
    Initializes Pygame, generates the fractal terrain, and enters the
    main game loop for visualization.
    """
    pygame.init() # Initialize all Pygame modules

    # Set up the display window.
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Fractal Landscape Generator") # Window title

    # --- Terrain Generation ---
    # Define the initial points for our terrain.
    # We start with a flat line across the bottom of the screen.
    # The y-coordinates will be modified by midpoint_displacement.
    initial_terrain_points = [(0, INITIAL_HEIGHT), (WIDTH, INITIAL_HEIGHT)]

    # Apply the midpoint displacement algorithm to generate the fractal terrain.
    # We pass the initial points and the roughness factor.
    midpoint_displacement(initial_terrain_points, ROUGHNESS)

    # The `initial_terrain_points` list now contains the (x, y) coordinates
    # defining our fractal landscape.

    # --- Game Loop ---
    running = True
    while running:
        # Event handling: Check for user input (like closing the window).
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # If the user clicks the close button
                running = False # Exit the loop

        # Drawing:
        # 1. Clear the screen with the sky color.
        screen.fill(SKY_COLOR)

        # 2. Draw the ground. This is a simple rectangle at the bottom.
        #    We find the highest point on the terrain to determine how high the ground goes.
        max_terrain_y = max(p[1] for p in initial_terrain_points)
        ground_height = HEIGHT - max_terrain_y
        pygame.draw.rect(screen, GROUND_COLOR, (0, max_terrain_y, WIDTH, ground_height))

        # 3. Draw the fractal terrain line.
        #    We iterate through the generated points and draw lines between consecutive points.
        #    The y-coordinates are often inverted in graphics (0,0 is top-left), so we
        #    subtract the y-value from HEIGHT to flip it for a natural-looking landscape.
        for i in range(len(initial_terrain_points) - 1):
            start_point = initial_terrain_points[i]
            end_point = initial_terrain_points[i+1]
            # Flip y-coordinates for screen display
            pygame.draw.line(screen, LINE_COLOR,
                             (start_point[0], HEIGHT - start_point[1]),
                             (end_point[0], HEIGHT - end_point[1]), 2) # Line thickness is 2

        # Update the display to show what we've drawn.
        pygame.display.flip()

    pygame.quit() # Uninitialize Pygame modules
    sys.exit() # Exit the Python script

# --- Example Usage ---
if __name__ == "__main__":
    # This block ensures that main() is called only when the script is
    # executed directly (not when imported as a module).
    main()