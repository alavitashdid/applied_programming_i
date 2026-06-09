from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

input_path = "data/processed/jma_tokyo_weekly_weather.csv"
output_path = "reports/figures/weekly_pop_by_area.png"

plt.rcParams["font.family"] = "Hiragino Sans"
sns.set_theme(style="whitegrid", font="Hiragino Sans")
Path("reports/figures").mkdir(parents=True, exist_ok=True)

weekly_weather_df = pd.read_csv(input_path)
weekly_weather_plot_df = weekly_weather_df.dropna(subset=["降水確率"]).copy()

summary_rows = []

for area in weekly_weather_plot_df["地域名"].unique():
    area_df = weekly_weather_plot_df[weekly_weather_plot_df["地域名"] == area]
    pop_description = area_df["降水確率"].describe()

    summary_rows.append({
        "地域名": area,
        "平均降水確率": pop_description["mean"],
        "最大降水確率": pop_description["max"],
        "データ数": int(pop_description["count"])
    })

pop_summary_df = pd.DataFrame(summary_rows)

print(pop_summary_df)

fig, ax = plt.subplots(figsize=(7, 5))

sns.barplot(
    data=pop_summary_df,
    x="平均降水確率",
    y="地域名",
    ax=ax
)

ax.set_title("地域別の平均降水確率")
ax.set_xlabel("平均降水確率（%）")
ax.set_ylabel("地域")
ax.set_xlim(0, 100)

plt.tight_layout()
plt.savefig(output_path, dpi=150)

print("saved:", output_path)
