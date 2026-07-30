from pathlib import Path
import matplotlib.pyplot as plt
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


def draw_pitch(ax):
    ax.plot([0, 105, 105, 0, 0], [0, 0, 68, 68, 0], color="black")
    ax.plot([52.5, 52.5], [0, 68], color="black")
    center_circle = plt.Circle(
        (52.5, 34), 9.15, color="black", fill=False, zorder=2
    )
    ax.add_patch(center_circle)
    ax.scatter(52.5, 34, color="black", zorder=2)
    ax.set_xlim(-5, 110)
    ax.set_ylim(-5, 73)
    ax.set_aspect("equal")


csv_path = Path("data/processed/alfheim_tracking_5fps.csv")
tracking_df = pd.read_csv(csv_path)

selected_tag_id = 1
max_frames = 150

player_df = (
    tracking_df[tracking_df["tag_id"] == selected_tag_id]
    .sort_values("frame")
    .head(max_frames)
)

fig, ax = plt.subplots(figsize=(10, 6.5))
draw_pitch(ax)

ax.plot(
    player_df["x_pos"],
    player_df["y_pos"],
    color="blue",
    linewidth=2,
    label="移動軌跡",
    zorder=2,
)

start_row = player_df.iloc[0]
end_row = player_df.iloc[-1]

ax.scatter(
    start_row["x_pos"],
    start_row["y_pos"],
    color="green",
    marker="o",
    s=150,
    edgecolors="black",
    label="始点",
    zorder=3,
)

ax.scatter(
    end_row["x_pos"],
    end_row["y_pos"],
    color="red",
    marker="X",
    s=150,
    edgecolors="black",
    label="終点",
    zorder=3,
)

ax.set_title(f"選手移動軌跡 (tag_id: {selected_tag_id}) - 30秒間")
ax.legend(loc="upper right", framealpha=0.9)

output_path = Path("reports/figures/player_trajectory.png")
output_path.parent.mkdir(parents=True, exist_ok=True)

plt.tight_layout()
plt.savefig(output_path, dpi=150, bbox_inches="tight")
plt.close(fig)

print("saved:", output_path)
