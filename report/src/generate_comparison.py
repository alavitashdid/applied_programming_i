from pathlib import Path
import pandas as pd

project_dir = Path(__file__).resolve().parents[1]
processed_dir = project_dir / "data/processed"

# CSVを読み込む
hibiya_df = pd.read_csv(
    processed_dir / "hibiya_line_2000_2005.csv"
)

hanzomon_df = pd.read_csv(
    processed_dir / "hanzomon_line_2000_2005.csv"
)

# 2路線を結合
comparison_df = pd.concat(
    [hibiya_df, hanzomon_df],
    ignore_index=True
)

# 年度・路線・駅順で並べる
comparison_df = comparison_df.sort_values(
    ["年度", "路線"]
).reset_index(drop=True)

# 確認
print(comparison_df)

print("\n路線別・年度別のデータ数")
print(
    comparison_df.groupby(
        ["年度", "路線"]
    )["駅名"].count()
)

# 保存
output_path = (
    processed_dir /
    "tokyo_metro_comparison_2000_2005.csv"
)

comparison_df.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print(f"\n保存しました: {output_path}")
