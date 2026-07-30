from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

plt.rcParams["font.family"] = "Hiragino Sans"
sns.set_theme(style="whitegrid", font="Hiragino Sans")

cpi_df = pd.read_csv(
    "data/processed/cpi_monthly.csv",
    parse_dates=["年月"],
)

target_df = cpi_df[
    (cpi_df["指標名"] == "総合")
    & (cpi_df["系列種別"].isin(["原数値", "季節調整値"]))
].copy()

target_df = target_df.sort_values(["系列種別", "年月"]).reset_index(drop=True)

target_df["1か月前指数"] = target_df.groupby("系列種別")["指数"].shift(1)

#式: ((当月指数 / 前月指数) - 1) * 100
target_df["前月比"] = (
    (target_df["指数"] / target_df["1か月前指数"]) - 1
) * 100

#2015年以降のデータに絞り込む
mom_df = target_df[target_df["年月"] >= "2015-01-01"]

fig, ax = plt.subplots(figsize=(11, 5))

sns.lineplot(
    data=mom_df,
    x="年月",
    y="前月比",
    hue="系列種別",
    ax=ax,
    alpha=0.8,
)

ax.axhline(0, color="gray", linewidth=1, linestyle="--")

ax.set_title("総合CPIの前月比：原数値 vs 季節調整値（2015年以降）")
ax.set_xlabel("年")
ax.set_ylabel("前月比（%）")
ax.legend(title="系列種別")

plt.tight_layout()

output_path = "reports/figures/cpi_monthly_change.png"
Path("reports/figures").mkdir(parents=True, exist_ok=True)
plt.savefig(output_path, dpi=150)

plt.show()
print("saved:", output_path)


#原数値の前月比は季節特有の規則的な変動に強く支配されるため、短期的な経済の基調を誤認しやすい。一方で、季節調整値の前月
#比をみることで、季節イベントの影響を消した純粋な前月からの物価の勢いや経済の転換点をクリアに観察できるようになる。
