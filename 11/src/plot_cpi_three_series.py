from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# グラフのフォントとスタイルの設定
plt.rcParams["font.family"] = "Hiragino Sans"
sns.set_theme(style="whitegrid", font="Hiragino Sans")

#新しい指標が含まれるCSVデータの読み込み
cpi_df = pd.read_csv(
    "data/processed/cpi_monthly.csv",
    parse_dates=["年月"],
)

target_indicators = [
    "総合",
    "生鮮食品を除く総合",
    "食料（酒類を除く）及びエネルギーを除く総合",
]

target_df = cpi_df[
    (cpi_df["系列種別"] == "原数値")
    & (cpi_df["指標名"].isin(target_indicators))
].copy()

#2015年以降のデータに絞り込む
recent_df = target_df[target_df["年月"] >= "2015-01-01"]

recent_df = recent_df.sort_values(["指標名", "年月"]).reset_index(drop=True)

fig, ax = plt.subplots(figsize=(11, 6))

sns.lineplot(
    data=recent_df,
    x="年月",
    y="指数",
    hue="指標名",
    ax=ax,
    linewidth=2,
)

ax.set_title("消費者物価指数（CPI）主要3系列の比較（2015年以降・原数値）")
ax.set_xlabel("年")
ax.set_ylabel("指数（2020年平均=100）")

ax.legend(title="指標名", bbox_to_anchor=(1.05, 1), loc="upper left")

plt.tight_layout()


output_path = "reports/figures/cpi_three_series.png"
Path("reports/figures").mkdir(parents=True, exist_ok=True)
plt.savefig(output_path, dpi=150)

plt.show()
print("saved:", output_path)
