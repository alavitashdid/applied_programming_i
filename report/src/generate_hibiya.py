from pathlib import Path
import pandas as pd

project_dir = Path(__file__).resolve().parents[1]
raw_dir = project_dir / "data/raw"
processed_dir = project_dir / "data/processed"
processed_dir.mkdir(exist_ok=True)

tokyo_files = {
    2000: ("00qytia1180.xls", "118表"),
    2001: ("01qytia1180.xls", "247"),
    2002: ("tn02qytia1180.xls", "1180"),
    2003: ("tn03qytia1180.xls", "1180"),
    2004: ("tn04qytia1180.xls", "1180"),
    2005: ("tn05qytia1200.xls", "1200")
}

hibiya_stations = [
    "北千住", "南千住", "三ノ輪", "入谷", "上野", "仲御徒町",
    "秋葉原", "小伝馬町", "人形町", "茅場町", "八丁堀", "築地",
    "東銀座", "銀座", "日比谷", "神谷町", "六本木", "広尾",
    "恵比寿", "中目黒"
]

records = []

for year, (filename, sheet_name) in tokyo_files.items():

    df = pd.read_excel(
        raw_dir / filename,
        sheet_name=sheet_name,
        header=None,
        engine="xlrd"
    )

    # 「日比谷線」が含まれるセルを探す
    hibiya_positions = []

    for i in df.index:
        for j, value in enumerate(df.loc[i].tolist()):
            if str(value).strip() == "日比谷線":
                hibiya_positions.append((i, j))

    # 日比谷線の駅を探す
    for station in hibiya_stations:

        found = False

        for i in df.index:

            row = df.loc[i].tolist()

            for j, value in enumerate(row):

                if str(value).strip() != station:
                    continue

                # 駅名の右側にある数値を確認
                for k in range(j + 1, min(j + 6, len(row))):

                    if pd.notna(row[k]):

                        try:
                            number = float(row[k])

                            # 乗車人員は千人単位で記載されている
                            if number > 0:

                                records.append({
                                    "年度": year,
                                    "駅名": station,
                                    "路線": "東京メトロ日比谷線",
                                    "事業者": "東京メトロ",
                                    "都県": "東京都",
                                    "指標": "乗車人員",
                                    "人数": int(number * 1000)
                                })

                                found = True
                                break

                        except (ValueError, TypeError):
                            continue

                if found:
                    break

            if found:
                break


hibiya_df = pd.DataFrame(records)

# 駅順を固定
station_order = {
    station: i
    for i, station in enumerate(hibiya_stations)
}

hibiya_df["駅順"] = hibiya_df["駅名"].map(station_order)

hibiya_df = (
    hibiya_df
    .sort_values(["年度", "駅順"])
    .drop(columns="駅順")
    .reset_index(drop=True)
)

# 年度ごとの駅数を確認
print("年度ごとの駅数")
print(hibiya_df.groupby("年度")["駅名"].count())

print("\nデータ")
print(hibiya_df)

# 120行になっているか確認
print(f"\n総行数: {len(hibiya_df)}")

if len(hibiya_df) == 120:
    output_path = processed_dir / "hibiya_line_2000_2005.csv"

    hibiya_df.to_csv(
        output_path,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"\n保存しました: {output_path}")

else:
    print("\n120行ではないため、CSV保存は行いません。")
