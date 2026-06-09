from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

input_path = "data/processed/jma_tokyo_weekly_temperature.csv"
output_path = "reports/figures/weekly_max_temperature_line.png"

plt.rcParams["font.family"] = "Hiragino Sans"
sns.set_theme(style="whitegrid", font="Hiragino Sans")
Path("reports/figures").mkdir(parents=True, exist_ok=True)

weekly_temperature_df = pd.read_csv(input_path)
weekly_temperature_plot_df = weekly_temperature_df.dropna(subset=["最高気温"]).copy()

fig, ax = plt.subplots(figsize=(8, 5))

sns.lineplot(
    data=weekly_temperature_plot_df,
    x="予報日",
    y="最高気温",
    hue="地点名",
    marker="o",
    linewidth=2,
    ax=ax
)

ax.set_title("地点別の週間最高気温予報")
ax.set_xlabel("予報日")
ax.set_ylabel("最高気温（℃）")
ax.legend(title="地点")

plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(output_path, dpi=150)

print("saved:", output_path)

#==========コメント======================================================================

#Pandasを使うと、データの検索や地域ごとのグループ分けを数行のコードでシンプルに記述でき、
#Seabornの hue="地点名" を使うと、地点ごとにグラフの線を自動で色分けして凡例まで作成してくれる。
#このようなライブラリを使う最大の利点は、複雑なグラフをデータ処理から色塗りまで手作業なしで一瞬で仕
#上げられる点にあるが、空欄のデータが裏側で自動的に除外されて描画されるなど、人の気づかないところで
#処理が進むリスクがあるため、実行前に元のデータを自分の目で確認しておくことが重要である。
