import csv
from pathlib import Path

output_path = "../data/processed/temperature_area_map.csv"

rows_out = [
    {
        "地点名": "東京",
        "地点コード": "44132",
        "対応する地域名": "東京地方",
        "対応する地域コード": "130010",
        "対応理由": "東京地方の気象観測を行う代表的な地点（気象庁本庁等）であるため。"
    },
    {
        "地点名": "大島",
        "地点コード": "44172",
        "対応する地域名": "伊豆諸島北部",
        "対応する地域コード": "130020",
        "対応理由": "大島は伊豆諸島北部に位置し、その一次細分区域の代表地点であるため。"
    },
    {
        "地点名": "八丈島",
        "地点コード": "44263",
        "対応する地域名": "伊豆諸島南部",
        "対応する地域コード": "130030",
        "対応理由": "八丈島は伊豆諸島南部に位置し、その一次細分区域の代表地点であるため。"
    },
    {
        "地点名": "父島",
        "地点コード": "44301",
        "対応する地域名": "小笠原諸島",
        "対応する地域コード": "130040",
        "対応理由": "父島は小笠原諸島に位置し、その一次細分区域の代表地点であるため。"
    }
]

fieldnames = ["地点名", "地点コード", "対応する地域名", "対応する地域コード", "対応理由"]

# 出力先ディレクトリが存在しない場合は作成する
Path(output_path).parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows_out)

print("saved:", output_path)
