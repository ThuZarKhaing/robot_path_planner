# Robot Path Planner

A visual path planning application that demonstrates three popular pathfinding algorithms: A\*, Dijkstra, and Rapidly-exploring Random Tree (RRT). Built with Python using Pygame for the interactive interface and Turtle for path animation.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## Features

- **Interactive Grid Interface** - Click to set start position, goal, and obstacles
- **Three Pathfinding Algorithms**:
  - **A\*** - Optimal pathfinding using heuristic
  - **Dijkstra** - Guaranteed shortest path
  - **RRT** - Probabilistic roadmap approach
- **Visual Animation** - Watch the algorithm explore and animate the final path
- **Real-time Visualization** - See open/closed sets and path construction

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/robot_path_planner.git
cd robot_path_planner
```

2. Install dependencies:

```bash
pip install pygame
```

## Usage

1. Run the application:

```bash
python main.py
```

2. **Controls**:
   - **Left Click**:
     - First click: Set start position (green)
     - Second click: Set goal position (red)
     - Subsequent clicks: Add obstacles (black)
   - **Right Click**: Reset a cell
   - **Keyboard**:
     - `A` - Run A\* algorithm
     - `D` - Run Dijkstra algorithm
     - `R` - Run RRT algorithm

3. After selecting start and goal, press any algorithm key to find and animate the path.

## Project Structure

```
robot_path_planner/
├── main.py          # Main application entry point
├── astar.py         # A* pathfinding algorithm
├── dijkstra.py      # Dijkstra's algorithm
├── rrt.py           # Rapidly-exploring Random Tree algorithm
├── spot.py          # Grid cell representation
├── grid.py          # Grid class (utility)
├── node.py          # Node class for pathfinding
├── utils.py         # Utility functions

## How It Works

### Grid System

The application creates a 30x30 grid where each cell can be:

- Empty (white)
- Start position (green)
- Goal position (red)
- Obstacle (black)
- Open set (cyan)
- Closed set (yellow)
- Path (purple)

### Algorithms

**A\* Search**

- Uses both actual cost (g) and heuristic estimate (h)
- Guarantees optimal path
- f = g + h where h is Manhattan distance

**Dijkstra**

- Explores equally in all directions
- Guarantees shortest path
- Uses priority queue based on cumulative cost

**RRT**

- Randomly samples points and grows a tree
- Less optimal but handles complex spaces
- Good for high-dimensional spaces

## Requirements

- Python 3.x
- pygame

## License

MIT License

## Contributing

Feel free to fork this project and add your own improvements!
