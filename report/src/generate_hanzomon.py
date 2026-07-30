from pathlib import Path
import pandas as pd

project_dir = Path(__file__).resolve().parents[1]
raw_dir = project_dir / "data/raw"
processed_dir = project_dir / "data/processed"
processed_dir.mkdir(exist_ok=True)

# 年度ごとのファイルとシート
tokyo_files = {
    2000: ("00qytia1180.xls", "118表"),
    2001: ("01qytia1180.xls", "247"),
    2002: ("tn02qytia1180.xls", "1180"),
    2003: ("tn03qytia1180.xls", "1180"),
    2004: ("tn04qytia1180.xls", "1180"),
    2005: ("tn05qytia1200.xls", "1200")
}

# 半蔵門線の駅順
hanzomon_stations = [
    "渋谷", "表参道", "青山一丁目", "永田町",
    "半蔵門", "九段下", "神保町", "大手町",
    "三越前", "水天宮前", "清澄白河",
    "住吉", "錦糸町", "押上"
]

# 各駅の開業年度
opening_year = {
    "渋谷": 2000,
    "表参道": 2000,
    "青山一丁目": 2000,
    "永田町": 2000,
    "半蔵門": 2000,
    "九段下": 2000,
    "神保町": 2000,
    "大手町": 2000,
    "三越前": 2000,
    "水天宮前": 2000,
    "清澄白河": 2003,
    "住吉": 2003,
    "錦糸町": 2003,
    "押上": 2003
}

records = []

for year, (filename, sheet_name) in tokyo_files.items():

    df = pd.read_excel(
        raw_dir / filename,
        sheet_name=sheet_name,
        header=None,
        engine="xlrd"
    )

    for station in hanzomon_stations:

        # 開業前なら「なし」
        if year < opening_year[station]:
            records.append({
                "年度": year,
                "駅名": station,
                "路線": "東京メトロ半蔵門線",
                "事業者": "東京メトロ",
                "都県": "東京都",
                "指標": "乗車人員",
                "人数": None
            })
            continue

        # 駅名が含まれる行を探す
        matches = df.apply(
            lambda row: station in row.astype(str).values,
            axis=1
        )

        found = False

        for i in df.index[matches]:

            row = df.loc[i].tolist()

            # 駅名の列を探す
            cols = [
                j for j, x in enumerate(row)
                if str(x).strip() == station
            ]

            for col in cols:

                # 駅名の右側2列目を乗車人員として取得
                if col + 2 >= len(row):
                    continue

                value = row[col + 2]

                if pd.notna(value):

                    try:
                        value = int(float(value)) * 1000

                        records.append({
                            "年度": year,
                            "駅名": station,
                            "路線": "東京メトロ半蔵門線",
                            "事業者": "東京メトロ",
                            "都県": "東京都",
                            "指標": "乗車人員",
                            "人数": value
                        })

                        found = True
                        break

                    except (ValueError, TypeError):
                        continue

            if found:
                break

        # 開業後なのにデータが見つからなかった場合
        if not found:

            records.append({
                "年度": year,
                "駅名": station,
                "路線": "東京メトロ半蔵門線",
                "事業者": "東京メトロ",
                "都県": "東京都",
                "指標": "乗車人員",
                "人数": None
            })


# DataFrame化
hanzomon_df = pd.DataFrame(records)

# 駅順を設定
station_order = {
    station: i
    for i, station in enumerate(hanzomon_stations)
}

hanzomon_df["駅順"] = hanzomon_df["駅名"].map(station_order)

# 年度 → 駅順の順番で並べる
hanzomon_df = hanzomon_df.sort_values(
    ["年度", "駅順"]
)

# 不要な駅順列を削除
hanzomon_df = hanzomon_df.drop(
    columns="駅順"
).reset_index(drop=True)


# 確認
print(hanzomon_df)

print("\n年度ごとの駅数")
print(
    hanzomon_df.groupby("年度")["駅名"].count()
)

print("\n年度ごとのデータ数")
print(
    hanzomon_df.groupby("年度")["人数"].count()
)


# CSV保存
output_path = (
    processed_dir /
    "hanzomon_line_2000_2005.csv"
)

hanzomon_df.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print(f"\n保存しました: {output_path}")
