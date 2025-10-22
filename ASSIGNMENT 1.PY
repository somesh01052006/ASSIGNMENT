import numpy as np
import matplotlib.pyplot as plt
INITIAL_POINTS = np.array([
    [1, 1],
    [3, 1],
    [3, 3],
    [1, 3],
    [1, 1] 
], dtype=float)


def translate(points, tx, ty):
    print(f"Applying Translation: tx={tx}, ty={ty}")
    translation_vector = np.array([tx, ty])
    return points + translation_vector

def scale(points, sx, sy):
    print(f"Applying Scaling: sx={sx}, sy={sy}")
    scaling_matrix = np.array([
        [sx, 0],
        [0, sy]
    ])
    return points @ scaling_matrix

def rotate(points, angle_deg):
    print(f"Applying Rotation: angle={angle_deg}°")
    angle_rad = np.deg2rad(angle_deg)
    cos_a = np.cos(angle_rad)
    sin_a = np.sin(angle_rad)
    rotation_matrix = np.array([
        [cos_a, -sin_a],
        [sin_a, cos_a]
    ])

    return points @ rotation_matrix

def plot_shape(ax, points, color, label):
    x = points[:, 0]
    y = points[:, 1]

    ax.plot(x, y, marker='o', linestyle='-', color=color, label=label, linewidth=2, markersize=5)

  
    mid_point_x = np.mean(x[:-1])
    mid_point_y = np.mean(y[:-1])
    ax.text(mid_point_x, mid_point_y, label.split('(')[0].strip(), fontsize=10, color=color, ha='center', va='center', weight='bold')

def main():
    
    fig, ax = plt.subplots(figsize=(10, 10))

  
    ax.set_xlim([-12, 12])
    ax.set_ylim([-12, 12])
    ax.set_aspect('equal', adjustable='box')
    ax.grid(True, linestyle=':', alpha=0.6)
    ax.axhline(0, color='black', linewidth=0.5)
    ax.axvline(0, color='black', linewidth=0.5)
    ax.set_title("2D Geometric Transformations Demonstration", fontsize=14, pad=20)

    
    original_points = INITIAL_POINTS.copy()
    plot_shape(ax, original_points, '#E63946', 'Original (Square)')

   
    translated_points = translate(original_points, tx=5, ty=6)
    plot_shape(ax, translated_points, '#457B9D', 'Translated (+5, +6)')

    
    scaled_points = scale(original_points, sx=2.0, sy=1.0)
    plot_shape(ax, scaled_points, '#2A9D8F', 'Scaled (x=2.0, y=1.0)')

    
    rotated_points = rotate(original_points, angle_deg=135)
    plot_shape(ax, rotated_points, '#F4A261', 'Rotated (135°)')

    
    print("\nApplying Combined Transformation (Rotation -> Translation)")
    rotated_combined = rotate(original_points, angle_deg=-90) 
    combined_points = translate(rotated_combined, tx=-7, ty=-7) 
    plot_shape(ax, combined_points, '#9D4EDD', 'Combined (Rot: -90°, Trans: -7,-7)')

    plt.legend(loc='upper right')
    plt.show()

if __name__ == '__main__':
    main()
