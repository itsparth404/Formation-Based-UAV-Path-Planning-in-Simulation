import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


FORMATION_NAME = "G"
FORMATION_SPACING = 5.0

# Relative drone positions that sketch a block letter "G" around the
# trajectory centroid. The centroid follows the planned path, while each
# drone keeps its own fixed offset from that centroid.
FORMATION_OFFSETS = np.array(
    [
        (-1.0, 1.0),
        (0.0, 1.0),
        (1.0, 1.0),
        (-1.0, 0.0),
        (-1.0, -1.0),
        (0.0, -1.0),
        (1.0, -1.0),
        (1.0, 0.0),
        (0.35, 0.0),
    ],
    dtype=float,
) * FORMATION_SPACING

N_DRONES = len(FORMATION_OFFSETS)


def get_drone_positions(centroid):
    """Return drone positions for a formation centered on ``centroid``."""
    centroid_x, centroid_y = centroid
    positions = []
    for drone_id, (dx, dy) in enumerate(FORMATION_OFFSETS):
        positions.append(
            {
                "drone_id": drone_id,
                "x": centroid_x + dx,
                "y": centroid_y + dy,
                "dx": dx,
                "dy": dy,
            }
        )
    return positions


def expand_to_drones(centroid_traj):
    """Expand a centroid trajectory into one trajectory per drone."""
    drone_trajs = []
    for drone_id, (dx, dy) in enumerate(FORMATION_OFFSETS):
        drone_traj = {}
        for key, val in centroid_traj.items():
            if isinstance(val, np.ndarray):
                drone_traj[key] = val.copy()
            else:
                drone_traj[key] = val
        drone_traj["x"] = centroid_traj["x"] + dx
        drone_traj["y"] = centroid_traj["y"] + dy
        drone_traj["drone_id"] = f"D{drone_id}"
        drone_traj["dx"] = dx
        drone_traj["dy"] = dy
        drone_trajs.append(drone_traj)
    return drone_trajs


def visualise_formation(save_path=None):
    """Create a static plot of the configured formation shape."""
    colours = plt.cm.plasma(np.linspace(0.15, 0.9, N_DRONES))

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_aspect("equal")
    ax.set_facecolor("#1a1a2e")
    fig.patch.set_facecolor("#16213e")

    xs = FORMATION_OFFSETS[:, 0]
    ys = FORMATION_OFFSETS[:, 1]
    ax.scatter(
        xs,
        ys,
        s=180,
        c=colours,
        zorder=3,
        edgecolors="white",
        linewidths=1.2,
    )

    for drone_id, (x, y) in enumerate(FORMATION_OFFSETS):
        ax.text(
            x,
            y,
            f"D{drone_id}",
            color="white",
            ha="center",
            va="center",
            fontsize=8,
            fontweight="bold",
            zorder=4,
        )

    skeleton = [
        (0, 1),
        (1, 2),
        (0, 3),
        (3, 4),
        (4, 5),
        (5, 6),
        (6, 7),
        (7, 8),
    ]
    for a, b in skeleton:
        ax.plot(
            [FORMATION_OFFSETS[a, 0], FORMATION_OFFSETS[b, 0]],
            [FORMATION_OFFSETS[a, 1], FORMATION_OFFSETS[b, 1]],
            color="#4a4a6a",
            linewidth=2,
            alpha=0.9,
            zorder=2,
        )

    margin = FORMATION_SPACING * 1.8
    ax.set_xlim(xs.min() - margin, xs.max() + margin)
    ax.set_ylim(ys.min() - margin, ys.max() + margin)
    ax.set_title(
        f"Formation Shape - Letter '{FORMATION_NAME}' ({N_DRONES} drones)",
        color="white",
        fontsize=12,
        fontweight="bold",
    )
    ax.set_xlabel("dx (units)", color="#a0a0c0")
    ax.set_ylabel("dy (units)", color="#a0a0c0")
    ax.tick_params(colors="#a0a0c0")
    for spine in ax.spines.values():
        spine.set_edgecolor("#333333")
    ax.grid(True, color="#333333", alpha=0.5)

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        fig.savefig(save_path, dpi=130, bbox_inches="tight")
        print(f"[formation] Formation shape saved -> {save_path}")
    plt.close(fig)
    return fig, ax


if __name__ == "__main__":
    print(f"Formation : {FORMATION_NAME}")
    print(f"N_DRONES  : {N_DRONES}")
    print("Offsets (dx, dy):")
    for drone_id, (dx, dy) in enumerate(FORMATION_OFFSETS):
        print(f"  D{drone_id}: ({dx:+.1f}, {dy:+.1f})")

    print("\nDrone positions at centroid (50, 50):")
    for position in get_drone_positions((50, 50)):
        print(position)

    visualise_formation(save_path=os.path.join("results", "formation_shape.png"))
    print("Formation visualisation complete.")
