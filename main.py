import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# === Grid Settings ===
grid_size = 30
num_agents = 50
num_exits = 3
num_obstacles = 80

# === Cell Codes ===
EMPTY = 0
WALL = 1
FIRE = 2
EXIT = 3
AGENT = 4

# === Colors for Visualization ===
color_dict = {
    EMPTY: 'white',
    WALL: 'black',
    FIRE: 'red',
    EXIT: 'limegreen',
    AGENT: 'royalblue'
}

# === Create Empty Grid ===


def create_grid():
    return np.zeros((grid_size, grid_size), dtype=int)

# === Randomly Place Entities ===


def place_entities(grid, entity_type, count):
    placed = 0
    while placed < count:
        x, y = random.randint(
            0, grid_size - 1), random.randint(0, grid_size - 1)
        if grid[x, y] == EMPTY:
            grid[x, y] = entity_type
            placed += 1

# === Plot Grid with Custom Colors ===


def plot_grid(grid):
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("Evacuation Grid - Initialization")

    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            cell_value = grid[i, j]
            color = color_dict[cell_value]
            square = patches.Rectangle(
                (j, i), 1, 1, facecolor=color, edgecolor='gray', linewidth=0.3)
            ax.add_patch(square)

    ax.set_xlim(0, grid.shape[1])
    ax.set_ylim(0, grid.shape[0])
    ax.set_aspect('equal')
    plt.gca().invert_yaxis()  # (0,0) at top-left like a matrix
    plt.tight_layout()
    plt.show()

# === Initialize Grid and Place Entities ===


def initialize():
    grid = create_grid()
    place_entities(grid, EXIT, num_exits)
    place_entities(grid, WALL, num_obstacles)
    place_entities(grid, FIRE, 1)
    place_entities(grid, AGENT, num_agents)
    return grid


# === Run the Phase ===
if __name__ == "__main__":
    grid = initialize()
    plot_grid(grid)
