from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.colors import ListedColormap
import numpy as np
import pandas as pd

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = [
    "Hiragino Maru Gothic Pro",
    "Yu Gothic",
    "Meiryo",
    "TakaoExGothic",
    "IPAexGothic",
    "DejaVu Sans",
]

input_path = Path("data/processed/alfheim_tracking_2fps.csv")
output_path = Path("reports/figures/alfheim_voronoi_2fps.gif")
fps = 2
grid_size = 0.5

tracking_df = pd.read_csv(input_path)
player_ids = sorted(tracking_df["tag_id"].unique())
frame_ids = sorted(tracking_df["frame"].unique())

x_centers = np.arange(grid_size / 2, 105, grid_size)
y_centers = np.arange(grid_size / 2, 68, grid_size)
grid_x, grid_y = np.meshgrid(x_centers, y_centers)

voronoi_colors = plt.colormaps["tab10"](np.arange(len(player_ids)))
voronoi_cmap = ListedColormap(voronoi_colors)

fig, ax = plt.subplots(figsize=(10, 6.5))

def draw_pitch(ax):
    ax.plot([0, 105, 105, 0, 0], [0, 0, 68, 68, 0], color="black")
    ax.plot([52.5, 52.5], [0, 68], color="black")
    center_circle = plt.Circle((52.5, 34), 9.15, color="black", fill=False, zorder=2)
    ax.add_patch(center_circle)
    ax.scatter(52.5, 34, color="black", zorder=2)
    ax.set_xlim(-5, 110)
    ax.set_ylim(-5, 73)
    ax.set_aspect("equal")

draw_pitch(ax)

voronoi_img = ax.imshow(
    np.zeros(grid_x.shape),
    extent=(0, 105, 0, 68),
    origin="lower",
    cmap=voronoi_cmap,
    alpha=0.42,
    interpolation="nearest",
    zorder=1,
)

players = ax.scatter([], [], c=[], cmap=voronoi_cmap, s=110, edgecolors="black", zorder=3)

labels = {
    tag_id: ax.text(0, 0, str(tag_id), ha="center", va="center", fontsize=8, color="white", weight="bold", zorder=4)
    for tag_id in player_ids
}

time_text = ax.text(0.02, 1.02, "", transform=ax.transAxes, fontsize=12)

def update(frame):
    global voronoi_img, players, time_text, labels
    frame_df = tracking_df[tracking_df["frame"] == frame].sort_values("tag_id").set_index("tag_id")
    positions = []
    colors = []

    for idx, tag_id in enumerate(player_ids):
        if tag_id not in frame_df.index:
            labels[tag_id].set_visible(False)
            continue
        x_pos = float(frame_df.loc[tag_id, "x_pos"])
        y_pos = float(frame_df.loc[tag_id, "y_pos"])
        positions.append([x_pos, y_pos])
        colors.append(idx)
        labels[tag_id].set_position((x_pos, y_pos))
        labels[tag_id].set_visible(True)

    if len(positions) == 0:
        return [voronoi_img, players, time_text, *labels.values()]

    player_points = np.asarray(positions)
    players.set_offsets(player_points)
    players.set_array(np.array(colors))

    distance_squared = (grid_x[:, :, None] - player_points[:, 0]) ** 2 + (grid_y[:, :, None] - player_points[:, 1]) ** 2
    nearest_player = distance_squared.argmin(axis=2)
    voronoi_img.set_data(nearest_player)
    
    elapsed = frame_df["elapsed_seconds"].iloc[0] if "elapsed_seconds" in frame_df.columns else frame / fps
    time_text.set_text(f"経過時間: {elapsed:4.1f} 秒")
    return [voronoi_img, players, time_text, *labels.values()]

animation = FuncAnimation(fig, update, frames=frame_ids, interval=1000 / fps, blit=False)
output_path.parent.mkdir(parents=True, exist_ok=True)

writer = PillowWriter(fps=fps)
animation.save(output_path, writer=writer, dpi=80)
plt.close(fig)
print("saved:", output_path)
