import numpy as np
import matplotlib.pyplot as plt

def dda_line(x1, y1, x2, y2):
    
   
    dx = x2 - x1
    dy = y2 - y1

   
    steps = int(max(abs(dx), abs(dy)))

    
    if steps == 0:
        return [x1], [y1]

  
    x_increment = dx / steps
    y_increment = dy / steps

  
    x = float(x1)
    y = float(y1)

 
    x_coords = []
    y_coords = []

    print(f"Drawing line from ({x1}, {y1}) to ({x2}, {y2}) over {steps} steps...")
    print(f"X Increment: {x_increment:.4f}, Y Increment: {y_increment:.4f}")

    
    for _ in range(steps + 1):
     
        x_plot = int(round(x))
        y_plot = int(round(y))
        x_coords.append(x_plot)
        y_coords.append(y_plot)

    
        x += x_increment
        y += y_increment

    return x_coords, y_coords

def plot_line(x1, y1, x2, y2, ax):
    """Calculates and plots the DDA line."""
    x_coords, y_coords = dda_line(x1, y1, x2, y2)

  
    ax.plot(x_coords, y_coords, 's', color='#264653', markersize=8, label='DDA Pixels')


    ax.plot([x1, x2], [y1, y2], '--', color='#E76F51', linewidth=1, label='Ideal Line')

    ax.plot(x1, y1, 'o', color='green', markersize=10, label='Start Point')
    ax.plot(x2, y2, 'o', color='red', markersize=10, label='End Point')

   
    min_x, max_x = min(x1, x2, min(x_coords)), max(x1, x2, max(x_coords))
    min_y, max_y = min(y1, y2, min(y_coords)), max(y1, y2, max(y_coords))

    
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



if __name__ == '__main__':
    line_segment_1 = (2, 3, 10, 8) 
    line_segment_2 = (-5, 1, 3, 15) 

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))
    fig.suptitle("Digital Differential Analyzer (DDA) Algorithm Visualization", fontsize=16)

  
    print("--- Demonstration 1: Gentle Slope (m < 1) ---")
    plot_line(*line_segment_1, ax1)

  
    print("\n--- Demonstration 2: Steep Slope (m > 1) ---")
    plot_line(*line_segment_2, ax2)

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()
