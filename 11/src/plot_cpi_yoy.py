from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

plt.rcParams["font.family"] = "Hiragino Sans"
sns.set_theme(style="whitegrid", font="Hiragino Sans")

#data/processed/cpi_monthly.csvを読み込む
#年月を日付型へ変換する
cpi_df = pd.read_csv(
    "data/processed/cpi_monthly.csv",
    parse_dates=["年月"],
)

#原数値だけを使用する
target_df = cpi_df[
    (cpi_df["系列種別"] == "原数値")
    & (cpi_df["指標名"].isin(["総合", "生鮮食品を除く総合"]))
].copy()

#指標ごとに年月の昇順へ並べる
target_df = target_df.sort_values(["指標名", "年月"]).reset_index(drop=True)

#指標ごとに12か月ラグを作る
target_df["12か月前指数"] = target_df.groupby("指標名")["指数"].shift(12)

#前年同月比を%で計算する
target_df["前年同月比"] = (
    (target_df["指数"] / target_df["12か月前指数"]) - 1
) * 100

yoy_df = target_df[target_df["年月"] >= "2000-01-01"]

fig, ax = plt.subplots(figsize=(10, 5))

#色で指標名を区別する
sns.lineplot(
    data=yoy_df,
    x="年月",
    y="前年同月比",
    hue="指標名",
    ax=ax,
)

#0%の水平線を表示する
ax.axhline(0, color="gray", linewidth=1)

ax.set_title("CPIの前年同月比（2000年以降・原数値）")
ax.set_xlabel("年")
ax.set_ylabel("前年同月比（%）")
ax.legend(title="指標名")

plt.tight_layout()

#reports/figures/cpi_yoy.pngとして保存する
output_path = "../reports/figures/cpi_yoy.png"
Path("../reports/figures").mkdir(parents=True, exist_ok=True)
plt.savefig(output_path, dpi=150)

plt.show()
print("saved:", output_path)
