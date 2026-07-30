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

csv_path = Path("data/processed/alfheim_tracking_5fps.csv")
tracking_df = pd.read_csv(csv_path)

results = (
    tracking_df.groupby("elapsed_seconds")
    .apply(
        lambda g: np.sqrt(
            (
                (g["x_pos"] - g["x_pos"].mean()) ** 2
                + (g["y_pos"] - g["y_pos"].mean()) ** 2
            ).mean()
        )
    )
    .reset_index(name="spread")
)

fig, ax = plt.subplots(figsize=(10, 6.5))
ax.plot(results["elapsed_seconds"], results["spread"], color="blue")

ax.set_title("チームの広がり（時系列変化）")
ax.set_xlabel("時間（秒）")
ax.set_ylabel("チームの広がり（m）")

output_path = Path("reports/figures/team_spread.png")
output_path.parent.mkdir(parents=True, exist_ok=True)

plt.tight_layout()
plt.savefig(output_path, dpi=150, bbox_inches="tight")
plt.close(fig)

print("saved:", output_path)

max_row = results.loc[results["spread"].idxmax()]
min_row = results.loc[results["spread"].idxmin()]
print(
    f"最大となる時刻: {max_row['elapsed_seconds']:.1f}秒 (広がり: {max_row['spread']:.2f}m)"
)
print(
    f"最小となる時刻: {min_row['elapsed_seconds']:.1f}秒 (広がり: {min_row['spread']:.2f}m)"
)
