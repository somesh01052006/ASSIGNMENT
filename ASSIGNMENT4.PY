#Write a program to draw a polygon using any line drawing algorithm.
import numpy as np
import matplotlib.pyplot as plt

def dda_line(x1, y1, x2, y2):
    """
    Implements the Digital Differential Analyzer (DDA) line drawing algorithm
    to find the set of pixels (x, y) that form a line segment.

    Args:
        x1 (int): Starting x-coordinate.
        y1 (int): Starting y-coordinate.
        x2 (int): Ending x-coordinate.
        y2 (int): Ending y-coordinate.

    Returns:
        tuple: A tuple containing two lists: (x_coords, y_coords) of the plotted pixels.
    """
    # 1. Calculate differences (deltas)
    dx = x2 - x1
    dy = y2 - y1

    # 2. Determine the number of steps (maximum of absolute differences)
    # This ensures that either dx or dy increment is 1 or -1 (or 0)
    steps = int(max(abs(dx), abs(dy)))

    # Handle the case where the start and end points are the same
    if steps == 0:
        return [x1], [y1]

    # 3. Calculate the increment for x and y
    x_increment = dx / steps
    y_increment = dy / steps

    # Initialize current coordinates
    x = float(x1)
    y = float(y1)

    # Lists to store the plotted pixel coordinates
    x_coords = []
    y_coords = []

    print(f"Drawing line from ({x1}, {y1}) to ({x2}, {y2}) over {steps} steps...")
    print(f"X Increment: {x_increment:.4f}, Y Increment: {y_increment:.4f}")

    # 4. Loop through the number of steps
    for _ in range(steps + 1):
        # 5. Plot the current pixel (rounding to the nearest integer)
        x_plot = int(round(x))
        y_plot = int(round(y))
        x_coords.append(x_plot)
        y_coords.append(y_plot)

        # 6. Update coordinates for the next step
        x += x_increment
        y += y_increment

    return x_coords, y_coords

def plot_line(x1, y1, x2, y2, ax):
    """Calculates and plots the DDA line."""
    x_coords, y_coords = dda_line(x1, y1, x2, y2)

    # Plot the pixels as squares ('s' marker) to represent the raster grid
    ax.plot(x_coords, y_coords, 's', color='#264653', markersize=8, label='DDA Pixels')

    # Plot the ideal line segment for comparison
    ax.plot([x1, x2], [y1, y2], '--', color='#E76F51', linewidth=1, label='Ideal Line')

    # Mark start and end points
    ax.plot(x1, y1, 'o', color='green', markersize=10, label='Start Point')
    ax.plot(x2, y2, 'o', color='red', markersize=10, label='End Point')

    # Set up the plot grid to resemble a pixel grid
    min_x, max_x = min(x1, x2, min(x_coords)), max(x1, x2, max(x_coords))
    min_y, max_y = min(y1, y2, min(y_coords)), max(y1, y2, max(y_coords))

    # Calculate padding for the axes
    x_range = max(10, max_x - min_x + 5)
    y_range = max(10, max_y - min_y + 5)

    ax.set_xticks(np.arange(min_x - 1, max_x + 2, 1))
    ax.set_yticks(np.arange(min_y - 1, max_y + 2, 1))

    ax.set_xlim(min_x - 1, max_x + 1)
    ax.set_ylim(min_y - 1, max_y + 1)
    ax.grid(True, linestyle='-', linewidth=0.5, color='gray')
    ax.set_aspect('equal', adjustable='box')
    ax.set_title(f"DDA Line Drawing: ({x1},{y1}) to ({x2},{y2})", fontsize=14)
    ax.legend()
    ax.tick_params(axis='both', which='major', labelsize=8)


# --- Main Demonstration ---
if __name__ == '__main__':
    # Define two example line segments
    line_segment_1 = (2, 3, 10, 8) # Gentle slope (m < 1)
    line_segment_2 = (-5, 1, 3, 15) # Steep slope (m > 1)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))
    fig.suptitle("Digital Differential Analyzer (DDA) Algorithm Visualization", fontsize=16)

    # Demonstrate Line Segment 1
    print("--- Demonstration 1: Gentle Slope (m < 1) ---")
    plot_line(*line_segment_1, ax1)

    # Demonstrate Line Segment 2
    print("\n--- Demonstration 2: Steep Slope (m > 1) ---")
    plot_line(*line_segment_2, ax2)

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()
