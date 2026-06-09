from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

input_path = "data/processed/jma_tokyo_weekly_temperature.csv"
output_path = "reports/figures/weekly_temperature_tokyo.png"

plt.rcParams["font.family"] = "Hiragino Sans"
sns.set_theme(style="whitegrid", font="Hiragino Sans")
Path("reports/figures").mkdir(parents=True, exist_ok=True)

weekly_temperature_df = pd.read_csv(input_path)
weekly_temperature_plot_df = weekly_temperature_df.dropna(subset=["最低気温", "最高気温"]).copy()
weekly_temperature_plot_df["気温差"] = weekly_temperature_plot_df["最高気温"] - weekly_temperature_plot_df["最低気温"]

summary_rows = []

for point in weekly_temperature_plot_df["地点名"].unique():
    point_df = weekly_temperature_plot_df[weekly_temperature_plot_df["地点名"] == point]
    temp_diff_description = point_df["気温差"].describe()

    summary_rows.append({
        "地点名": point,
        "平均気温差": temp_diff_description["mean"],
        "最大気温差": temp_diff_description["max"],
        "データ数": int(temp_diff_description["count"])
    })

temperature_diff_summary_df = pd.DataFrame(summary_rows)

print(temperature_diff_summary_df)

fig, ax = plt.subplots(figsize=(7, 5))

sns.barplot(
    data=temperature_diff_summary_df,
    x="平均気温差",
    y="地点名",
    ax=ax
)

ax.set_title("地点別の平均気温差")
ax.set_xlabel("平均気温差（℃）")
ax.set_ylabel("地点")

plt.tight_layout()
plt.savefig(output_path, dpi=150)

print("saved:", output_path)
