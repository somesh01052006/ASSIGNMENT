import numpy as np
import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    """
    Implements the Bresenham line drawing algorithm to find the set of
    pixels (x, y) that form a line segment using only integer arithmetic.

    Args:
        x1 (int): Starting x-coordinate.
        y1 (int): Starting y-coordinate.
        x2 (int): Ending x-coordinate.
        y2 (int): Ending y-coordinate.

    Returns:
        tuple: A tuple containing two lists: (x_coords, y_coords) of the plotted pixels.
    """
    # 1. Determine direction and differences
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    # Determine the step direction for x and y
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    # Keep track of whether we need to swap x and y (for steep lines, |m| > 1)
    swap = False

    # 2. Normalize to Octant 1 (0 <= m <= 1) by swapping dx and dy if needed
    if dy > dx:
        dx, dy = dy, dx  # Swap dx and dy
        swap = True

    # 3. Calculate initial decision parameter (P_k)
    # P_k = 2 * dy - dx
    p = 2 * dy - dx

    # Constants for subsequent decision parameter updates
    # P_k + 1 (if p < 0) = P_k + 2 * dy
    p_increment_if_no_change = 2 * dy
    # P_k + 1 (if p >= 0) = P_k + 2 * dy - 2 * dx
    p_increment_if_change = 2 * (dy - dx)

    # Initialize current coordinates
    x, y = x1, y1
    x_coords = []
    y_coords = []

    print(f"Drawing line from ({x1}, {y1}) to ({x2}, {y2}) over {dx} steps (main axis: {'Y' if swap else 'X'})...")

    # 4. Loop for the length of the major axis (dx after potential swap)
    for i in range(dx + 1):
        # 5. Plot the current pixel
        x_coords.append(x)
        y_coords.append(y)

        # 6. Update the decision parameter and coordinates
        if p >= 0:
            # The next pixel is (x+1, y+1) for shallow lines (or (x, y+1) for steep lines)
            if swap:
                x += sx # Steep: Increment non-major axis (x)
            else:
                y += sy # Shallow: Increment non-major axis (y)

            # P_k+1 = P_k + 2 * (dy - dx)
            p += p_increment_if_change

        else:
            # P_k+1 = P_k + 2 * dy
            p += p_increment_if_no_change

        # Always increment the major axis (x for shallow, y for steep)
        if swap:
            y += sy # Steep: Increment major axis (y)
        else:
            x += sx # Shallow: Increment major axis (x)

    return x_coords, y_coords

def plot_line(x1, y1, x2, y2, ax, title_suffix=""):
    """Calculates and plots the Bresenham line."""
    x_coords, y_coords = bresenham_line(x1, y1, x2, y2)

    # Plot the pixels as squares ('s' marker) to represent the raster grid
    ax.plot(x_coords, y_coords, 's', color='#264653', markersize=8, label='Bresenham Pixels')

    # Plot the ideal line segment for comparison
    ax.plot([x1, x2], [y1, y2], '--', color='#E76F51', linewidth=1, label='Ideal Line')

    # Mark start and end points
    ax.plot(x1, y1, 'o', color='green', markersize=10, label='Start Point')
    ax.plot(x2, y2, 'o', color='red', markersize=10, label='End Point')

    # Set up the plot grid to resemble a pixel grid
    all_x = x_coords + [x1, x2]
    all_y = y_coords + [y1, y2]
    min_x, max_x = min(all_x), max(all_x)
    min_y, max_y = min(all_y), max(all_y)

    ax.set_xticks(np.arange(min_x - 1, max_x + 2, 1))
    ax.set_yticks(np.arange(min_y - 1, max_y + 2, 1))

    ax.set_xlim(min_x - 1, max_x + 1)
    ax.set_ylim(min_y - 1, max_y + 1)
    ax.grid(True, linestyle='-', linewidth=0.5, color='gray')
    ax.set_aspect('equal', adjustable='box')
    ax.set_title(f"Bresenham Line Drawing: ({x1},{y1}) to ({x2},{y2}) {title_suffix}", fontsize=14)
    ax.legend()
    ax.tick_params(axis='both', which='major', labelsize=8)


# --- Main Demonstration ---
if __name__ == '__main__':
    # Define four example line segments covering different octants/slopes
    line_segment_1 = (2, 3, 10, 8)       # Octant 1: Gentle slope (0 < m < 1)
    line_segment_2 = (1, 15, 8, 3)       # Octant 8: Negative gentle slope
    line_segment_3 = (-5, 1, 3, 15)      # Octant 2: Steep slope (m > 1)
    line_segment_4 = (10, -5, -2, -10)   # Octant 6: Negative steep slope, drawing left

    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(18, 16))
    fig.suptitle("Bresenham Line Drawing Algorithm Visualization (All Octants Handled)", fontsize=18)

    # Demonstrate Line Segment 1 (Shallow Positive)
    print("--- Demonstration 1: Gentle Positive Slope (0 < m < 1) ---")
    plot_line(*line_segment_1, ax1)

    # Demonstrate Line Segment 2 (Shallow Negative)
    print("\n--- Demonstration 2: Gentle Negative Slope ---")
    plot_line(*line_segment_2, ax2)

    # Demonstrate Line Segment 3 (Steep Positive)
    print("\n--- Demonstration 3: Steep Positive Slope (m > 1) ---")
    plot_line(*line_segment_3, ax3)

    # Demonstrate Line Segment 4 (Steep Negative, Reverse Direction)
    print("\n--- Demonstration 4: Steep Negative Slope (Reverse Direction) ---")
    plot_line(*line_segment_4, ax4)

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()
import numpy as np
import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    """
    Implements the Bresenham line drawing algorithm to find the set of
    pixels (x, y) that form a line segment using only integer arithmetic.

    Args:
        x1 (int): Starting x-coordinate.
        y1 (int): Starting y-coordinate.
        x2 (int): Ending x-coordinate.
        y2 (int): Ending y-coordinate.

    Returns:
        tuple: A tuple containing two lists: (x_coords, y_coords) of the plotted pixels.
    """
    # 1. Determine direction and differences
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    # Determine the step direction for x and y
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    # Keep track of whether we need to swap x and y (for steep lines, |m| > 1)
    swap = False

    # 2. Normalize to Octant 1 (0 <= m <= 1) by swapping dx and dy if needed
    if dy > dx:
        dx, dy = dy, dx  # Swap dx and dy
        swap = True

    # 3. Calculate initial decision parameter (P_k)
    # P_k = 2 * dy - dx
    p = 2 * dy - dx

    # Constants for subsequent decision parameter updates
    # P_k + 1 (if p < 0) = P_k + 2 * dy
    p_increment_if_no_change = 2 * dy
    # P_k + 1 (if p >= 0) = P_k + 2 * dy - 2 * dx
    p_increment_if_change = 2 * (dy - dx)

    # Initialize current coordinates
    x, y = x1, y1
    x_coords = []
    y_coords = []

    print(f"Drawing line from ({x1}, {y1}) to ({x2}, {y2}) over {dx} steps (main axis: {'Y' if swap else 'X'})...")

    # 4. Loop for the length of the major axis (dx after potential swap)
    for i in range(dx + 1):
        # 5. Plot the current pixel
        x_coords.append(x)
        y_coords.append(y)

        # 6. Update the decision parameter and coordinates
        if p >= 0:
            # The next pixel is (x+1, y+1) for shallow lines (or (x, y+1) for steep lines)
            if swap:
                x += sx # Steep: Increment non-major axis (x)
            else:
                y += sy # Shallow: Increment non-major axis (y)

            # P_k+1 = P_k + 2 * (dy - dx)
            p += p_increment_if_change

        else:
            # P_k+1 = P_k + 2 * dy
            p += p_increment_if_no_change

        # Always increment the major axis (x for shallow, y for steep)
        if swap:
            y += sy # Steep: Increment major axis (y)
        else:
            x += sx # Shallow: Increment major axis (x)

    return x_coords, y_coords

def plot_line(x1, y1, x2, y2, ax, title_suffix=""):
    """Calculates and plots the Bresenham line."""
    x_coords, y_coords = bresenham_line(x1, y1, x2, y2)

    # Plot the pixels as squares ('s' marker) to represent the raster grid
    ax.plot(x_coords, y_coords, 's', color='#264653', markersize=8, label='Bresenham Pixels')

    # Plot the ideal line segment for comparison
    ax.plot([x1, x2], [y1, y2], '--', color='#E76F51', linewidth=1, label='Ideal Line')

    # Mark start and end points
    ax.plot(x1, y1, 'o', color='green', markersize=10, label='Start Point')
    ax.plot(x2, y2, 'o', color='red', markersize=10, label='End Point')

    # Set up the plot grid to resemble a pixel grid
    all_x = x_coords + [x1, x2]
    all_y = y_coords + [y1, y2]
    min_x, max_x = min(all_x), max(all_x)
    min_y, max_y = min(all_y), max(all_y)

    ax.set_xticks(np.arange(min_x - 1, max_x + 2, 1))
    ax.set_yticks(np.arange(min_y - 1, max_y + 2, 1))

    ax.set_xlim(min_x - 1, max_x + 1)
    ax.set_ylim(min_y - 1, max_y + 1)
    ax.grid(True, linestyle='-', linewidth=0.5, color='gray')
    ax.set_aspect('equal', adjustable='box')
    ax.set_title(f"Bresenham Line Drawing: ({x1},{y1}) to ({x2},{y2}) {title_suffix}", fontsize=14)
    ax.legend()
    ax.tick_params(axis='both', which='major', labelsize=8)


# --- Main Demonstration ---
if __name__ == '__main__':
    # Define four example line segments covering different octants/slopes
    line_segment_1 = (2, 3, 10, 8)       # Octant 1: Gentle slope (0 < m < 1)
    line_segment_2 = (1, 15, 8, 3)       # Octant 8: Negative gentle slope
    line_segment_3 = (-5, 1, 3, 15)      # Octant 2: Steep slope (m > 1)
    line_segment_4 = (10, -5, -2, -10)   # Octant 6: Negative steep slope, drawing left

    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(18, 16))
    fig.suptitle("Bresenham Line Drawing Algorithm Visualization (All Octants Handled)", fontsize=18)

    # Demonstrate Line Segment 1 (Shallow Positive)
    print("--- Demonstration 1: Gentle Positive Slope (0 < m < 1) ---")
    plot_line(*line_segment_1, ax1)

    # Demonstrate Line Segment 2 (Shallow Negative)
    print("\n--- Demonstration 2: Gentle Negative Slope ---")
    plot_line(*line_segment_2, ax2)

    # Demonstrate Line Segment 3 (Steep Positive)
    print("\n--- Demonstration 3: Steep Positive Slope (m > 1) ---")
    plot_line(*line_segment_3, ax3)

    # Demonstrate Line Segment 4 (Steep Negative, Reverse Direction)
    print("\n--- Demonstration 4: Steep Negative Slope (Reverse Direction) ---")
    plot_line(*line_segment_4, ax4)

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()
