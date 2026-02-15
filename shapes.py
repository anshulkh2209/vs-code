import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Create a figure and axis
fig, ax = plt.subplots(1, 1, figsize=(12, 8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect('equal')
ax.axis('off')

# Title
fig.suptitle('5 Types of Shapes', fontsize=20, fontweight='bold', y=0.98)

# Shape 1: Circle
circle = patches.Circle((1.5, 7), 0.8, linewidth=2, edgecolor='blue', facecolor='lightblue')
ax.add_patch(circle)
ax.text(1.5, 5.5, 'Circle', ha='center', fontsize=12, fontweight='bold')

# Shape 2: Square
square = patches.Rectangle((3.5, 6.2), 1.6, 1.6, linewidth=2, edgecolor='green', facecolor='lightgreen')
ax.add_patch(square)
ax.text(4.3, 5.5, 'Square', ha='center', fontsize=12, fontweight='bold')

# Shape 3: Triangle
triangle = patches.Polygon([(6.5, 6.2), (7.3, 8), (7.7, 6.2)], 
                          linewidth=2, edgecolor='red', facecolor='lightcoral')
ax.add_patch(triangle)
ax.text(7, 5.5, 'Triangle', ha='center', fontsize=12, fontweight='bold')

# Shape 4: Rectangle
rectangle = patches.Rectangle((8.5, 6.5), 1.2, 1, linewidth=2, edgecolor='purple', facecolor='plum')
ax.add_patch(rectangle)
ax.text(9.1, 5.5, 'Rectangle', ha='center', fontsize=12, fontweight='bold')

# Shape 5: Pentagon
pentagon_angles = np.linspace(0, 2*np.pi,6)
pentagon_x = 2.5 + 0.8 * np.cos(pentagon_angles)
pentagon_y = 2.5 + 0.8 * np.sin(pentagon_angles)
pentagon = patches.Polygon(np.column_stack([pentagon_x, pentagon_y]), 
                          linewidth=2, edgecolor='orange', facecolor='lightyellow')
ax.add_patch(pentagon)
ax.text(2.5, 0.8, 'Pentagon', ha='center', fontsize=12, fontweight='bold')

# Shape 6: Hexagon (bonus)
hexagon_angles = np.linspace(0, 2*np.pi, 7)
hexagon_x = 5 + 0.8 * np.cos(hexagon_angles)
hexagon_y = 2.5 + 0.8 * np.sin(hexagon_angles)
hexagon = patches.Polygon(np.column_stack([hexagon_x, hexagon_y]), 
                         linewidth=2, edgecolor='brown', facecolor='wheat')
ax.add_patch(hexagon)
ax.text(5, 0.8, 'Hexagon', ha='center', fontsize=12, fontweight='bold')

# Shape 7: Star (bonus)
star_angles = np.linspace(0, 2*np.pi, 11)
star_r = np.where(np.arange(11) % 2 == 0, 0.8, 0.3)
star_x = 7.5 + star_r * np.cos(star_angles)
star_y = 2.5 + star_r * np.sin(star_angles)
star = patches.Polygon(np.column_stack([star_x, star_y]), 
                      linewidth=2, edgecolor='cyan', facecolor='lightcyan')
ax.add_patch(star)
ax.text(7.5, 0.8, 'Star', ha='center', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.show()
