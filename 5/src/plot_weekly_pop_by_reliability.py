from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

input_path = "data/processed/jma_tokyo_weekly_weather.csv"
output_path = "reports/figures/weekly_pop_by_reliability.png"

plt.rcParams["font.family"] = "Hiragino Sans"
sns.set_theme(style="whitegrid", font="Hiragino Sans")
Path("reports/figures").mkdir(parents=True, exist_ok=True)

weekly_weather_df = pd.read_csv(input_path)
weekly_weather_plot_df = weekly_weather_df.dropna(subset=["降水確率", "信頼度"]).copy()
weekly_weather_plot_df = weekly_weather_plot_df[weekly_weather_plot_df["信頼度"].isin(["A", "B", "C"])]

summary_rows = []

for reliability in sorted(weekly_weather_plot_df["信頼度"].unique()):
    reliability_df = weekly_weather_plot_df[weekly_weather_plot_df["信頼度"] == reliability]
    pop_description = reliability_df["降水確率"].describe()

    summary_rows.append({
        "信頼度": reliability,
        "平均降水確率": pop_description["mean"],
        "データ数": int(pop_description["count"])
    })

pop_summary_df = pd.DataFrame(summary_rows)

print(pop_summary_df)

fig, ax = plt.subplots(figsize=(6, 5))

sns.barplot(
    data=pop_summary_df,
    x="信頼度",
    y="平均降水確率",
    ax=ax,
    palette="Blues_r"
)

ax.set_title("信頼度別の平均降水確率")
ax.set_xlabel("信頼度")
ax.set_ylabel("平均降水確率（%）")
ax.set_ylim(0, 100)

plt.tight_layout()
plt.savefig(output_path, dpi=150)

print("saved:", output_path)

#==========コメント====================================

#信頼度（A, B, C）が空欄のデータは集計から除外して扱った。気象庁の配信ルールにより、明日や明後日とい#った直近の予報には信頼度が記載されないため、今回のグラフには3日後以降の予報のみが反映されている点に
#注意が必要である。
#出力された信頼度ごとのデータ数を確認すると、大部分が信頼度Bに集中しており、AやCのデータ数は少なかっ#た。このようにデータ数に大きな偏りがあるため、今回の限られた期間のデータだけでAやCの傾向を完全に断
#定するのは不十分である。
#信頼度ごとの傾向を評価する際、平均値だけを見て判断するのは適切ではない。平均値はたった1日の大雨に全
#体が引っ張られてしまう弱点があるため、今後は降水確率の最大値・最小値の幅を同時に確認したり、データ
#の散らばり具合が視覚的にわかる箱ひげ図を併用して分析を進める必要がある。
