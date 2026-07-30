from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

plt.rcParams["font.family"] = "Hiragino Sans"
sns.set_theme(style="whitegrid", font="Hiragino Sans")


cpi_df = pd.read_csv("data/processed/cpi_monthly.csv", parse_dates=["年月"])
total_raw_df = (
    cpi_df[(cpi_df["指標名"] == "総合") & (cpi_df["系列種別"] == "原数値")]
    .sort_values("年月")
    .reset_index(drop=True)
)
total_raw_df["12か月前指数"] = total_raw_df["指数"].shift(12)
total_raw_df["CPI前年同月比"] = (
    (total_raw_df["指数"] / total_raw_df["12か月前指数"]) - 1
) * 100

unemp_df = pd.read_csv(
    "data/processed/unemployment_monthly.csv", parse_dates=["年月"]
)

comparison_df = pd.merge(
    total_raw_df[["年月", "CPI前年同月比"]], unemp_df, on="年月"
).dropna()

comparison_df["年"] = comparison_df["年月"].dt.year


# グラフの描画（2つの散布図を横に並べる）
fig, axes = plt.subplots(1, 2, figsize=(16, 6), sharey=True)

sns.scatterplot(
    data=comparison_df,
    x="完全失業率",
    y="CPI前年同月比",
    ax=axes[0],
    color="steelblue",
    alpha=0.7,
)
axes[0].set_title("通常の散布図 (全期間一括)")
axes[0].set_xlabel("完全失業率（%）")
axes[0].set_ylabel("CPI前年同月比（%）")


comparison_df = comparison_df.sort_values("年月")
axes[1].plot(
    comparison_df["完全失業率"],
    comparison_df["CPI前年同月比"],
    color="gray",
    linewidth=1,
    alpha=0.5,
    zorder=1,  # 線の描画順を下にする
)

scatter = axes[1].scatter(
    comparison_df["完全失業率"],
    comparison_df["CPI前年同月比"],
    c=comparison_df["年"],
    cmap="viridis",
    alpha=0.8,
    edgecolors="w",
    linewidths=0.5,
    zorder=2,
)
axes[1].set_title("時間経過の経路と経年変化 (カラーバー付き)")
axes[1].set_xlabel("完全失業率（%）")

cbar = fig.colorbar(scatter, ax=axes[1])
cbar.set_label("観測年", rotation=270, labelpad=15)
cbar.ax.yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, p: f"{int(x)}年")
)

plt.tight_layout()


output_path = "reports/figures/cpi_unemployment_time_order.png"
Path("reports/figures").mkdir(parents=True, exist_ok=True)
plt.savefig(output_path, dpi=150)

plt.show()
print("saved:", output_path)



#通常の散布図では失業率と物価の間に一様の右下がりの相関があるように見えるが、時系列の経路と経年変化を可視化すると、全期#
#間を単一の直線だけで説明することは不適切であると判断できる。
#時系列の描くループ構造は、雇用と物価の間に時間的なラグがあることを示している。
#特に2022年以降のデータは、海外発の供給ショックにより過去のトレンドから上方に大きく乖離している。したがって、物価と雇用
#の関係を正しく捉えるためには、全期間を一括せず経済構造の変化やショックの時期ごとに区切って分析すべきである。
