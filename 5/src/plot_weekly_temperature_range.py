from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

input_path = "data/processed/jma_tokyo_weekly_temperature.csv"
output_path = "reports/figures/weekly_temperature_range_tokyo.png"

plt.rcParams["font.family"] = "Hiragino Sans"
sns.set_theme(style="whitegrid", font="Hiragino Sans")
Path("reports/figures").mkdir(parents=True, exist_ok=True)

weekly_temperature_df = pd.read_csv(input_path)
tokyo_df = weekly_temperature_df[weekly_temperature_df["地点名"] == "東京"].copy()
tokyo_df = tokyo_df.dropna(subset=["最高気温", "最高気温上限", "最高気温下限"])

fig, ax = plt.subplots(figsize=(8, 5))

ax.fill_between(
    tokyo_df["予報日"],
    tokyo_df["最高気温下限"],
    tokyo_df["最高気温上限"],
    color="salmon",
    alpha=0.3,
    label="最高気温の予報範囲"
)

ax.plot(
    tokyo_df["予報日"],
    tokyo_df["最高気温"],
    marker="o",
    color="crimson",
    linewidth=2,
    label="最高気温の予報値"
)

ax.set_title("東京の最高気温予報（予報値と予報幅）")
ax.set_xlabel("予報日")
ax.set_ylabel("気温（℃）")
ax.legend(loc="upper right")

plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(output_path, dpi=150)

print("saved:", output_path)

#==========コメント=======================================

#グラフを確認すると、数日先の日付の予報幅が最も広くなっている。これは、その日の気温予測の不確実性が
#高く、当日の天候のブレによって気温が大きく変わるリスクがあり、
#予報の信頼度が低いことを意味している。単なる折れ線グラフでは、最も確率が高い気温の目安、しか分から
#なかった。しかし予報幅が加わったことで、予測のブレやリスクの大きさ、まで読み取れるようになり、グラ
#フから得られる情報量が格段に増加したと言える。
