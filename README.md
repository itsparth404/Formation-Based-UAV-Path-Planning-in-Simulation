# Formation-Based UAV Path Planning in Simulation

Python simulation for planning and visualising a multi-UAV formation path through a 2D obstacle map. The project uses A* search for obstacle-aware path planning, spline-based trajectory generation, and a fixed letter-shaped drone formation to compare fast and energy-conscious motion profiles.

## Overview

The simulation models a UAV swarm moving from a start point to a goal point while avoiding a circular obstacle with an added safety margin. A centroid path is planned first, then expanded into individual drone trajectories using fixed offsets that form a letter `G` formation.

The pipeline includes:

- 2D map generation with configurable obstacle and safety radius
- Grid-based A* path planning with 8-direction motion
- Line-of-sight path pruning for smoother waypoints
- Cubic-spline trajectory generation
- Minimum-time and minimum-energy trajectory comparison
- Multi-drone formation expansion
- Static plots and animated GIF output

## Repository Structure

```text
.
├── formation.py              # Formation offsets and drone trajectory expansion
├── map_setup.py              # Map constants, obstacle grid, and map visualisation
├── path_planner.py           # A* planner and path smoothing
├── trajectory.py             # Spline trajectories and trajectory metrics
├── simulate.py               # End-to-end simulation runner
├── requirements.txt          # Python dependencies
└── results/                  # Generated plots and animation
```

## Results

The current output artifacts are stored in `results/`:

- `path_plot.png`: planned A* path around the obstacle
- `trajectory_comparison.png`: speed and acceleration comparison
- `formation_shape.png`: configured 9-drone letter formation
- `formation_animation.gif`: side-by-side formation animation for minimum-time and minimum-energy profiles

## Installation

Use Python 3.9 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

Run the full simulation:

```bash
python3 simulate.py
```

This generates or refreshes the plots and animation in the `results/` directory.

You can also run individual modules:

```bash
python3 map_setup.py
python3 path_planner.py
python3 trajectory.py
python3 formation.py
```

## How It Works

1. `map_setup.py` builds a 100 x 100 grid map with a circular obstacle at the center.
2. `path_planner.py` converts start and goal positions to grid cells and runs A* search.
3. The raw grid path is pruned using line-of-sight checks to reduce unnecessary turns.
4. `trajectory.py` fits cubic splines through the waypoints and samples two profiles:
   - minimum-time: faster constant-speed traversal
   - minimum-energy: smoother speed profile with acceleration and deceleration phases
5. `formation.py` offsets the centroid trajectory into one path per drone.
6. `simulate.py` saves visual outputs and prints summary metrics.

## Configuration

Main map parameters are defined in `map_setup.py`:

```python
MAP_WIDTH = 100
MAP_HEIGHT = 100
START = (5, 50)
GOAL = (95, 50)
OBSTACLE_CENTER = (50, 50)
OBSTACLE_RADIUS = 10
SAFETY_MARGIN = 3
GRID_RESOLUTION = 1
```

Trajectory speeds are defined in `trajectory.py`:

```python
MIN_TIME_SPEED = 18.0
MIN_ENERGY_SPEED = 6.0
DT = 0.05
```

Formation geometry is defined in `formation.py` through `FORMATION_OFFSETS`.

## Dependencies

- NumPy
- SciPy
- Matplotlib
- Pillow

Install them with:

```bash
pip install -r requirements.txt
```

## Notes

- The energy value is a proxy computed from integrated squared acceleration, not a full UAV battery or aerodynamic model.
- The formation is maintained with fixed offsets from the centroid path.
- The simulation is intended for path-planning and trajectory-visualisation experiments.
