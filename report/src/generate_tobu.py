from pathlib import Path
import pandas as pd

project_dir = Path(__file__).resolve().parents[1]
raw_dir = project_dir / "data/raw"
processed_dir = project_dir / "data/processed"
processed_dir.mkdir(exist_ok=True)

# 対象駅（当時の駅名を使用）
tobu_stations = [
    "久喜", "和戸", "東武動物公園", "姫宮", "北春日部", "春日部", 
    "一ノ割", "武里", "せんげん台", "大袋", "北越谷", "越谷", 
    "新越谷", "蒲生", "新田", "松原団地", "草加", "谷塚",
    "杉戸高野台", "幸手", "南栗橋"
]

tobu_files = {
    2000: ("28278.xls", "110-5"),
    2001: ("28581.xls", "110-5"),
    2002: ("28869.xls", "8-1(5)"),
    2003: ("30447.xls", "8-1-3"),
    2004: ("30700.xls", "8-1(3)"),
    2005: ("52360.xls", "8-1(3)")
}

records = []

for year, (filename, sheet_name) in tobu_files.items():
    try:
        df = pd.read_excel(raw_dir / filename, sheet_name=sheet_name, header=None, engine="xlrd")
        print(f"\n===== {year}年度 - {filename} =====")
        
        for station in tobu_stations:
            found = False
            for i, row in df.iterrows():
                row_str = row.astype(str).str.strip()
                if station in row_str.values:
                    col_idx = row_str[row_str == station].index[0]
                    
                    for offset in [1, 2, 3]:
                        if col_idx + offset < len(row):
                            value = row.iloc[col_idx + offset]
                            if pd.notna(value):
                                try:
                                    num = int(float(value))
                                    if 10000 <= num <= 10000000:   # 現実的な人数範囲
                                        display_name = "獨協大学前" if station == "松原団地" else station
                                        records.append({
                                            "年度": year,
                                            "駅名": display_name,
                                            "路線": "東武伊勢崎線" if station not in ["杉戸高野台", "幸手", "南栗橋"] else "東武日光線",
                                            "事業者": "東武鉄道",
                                            "都県": "埼玉県",
                                            "指標": "乗車人員",
                                            "人数": num
                                        })
                                        print(f"✓ {display_name}: {num:,} 人")
                                        found = True
                                        break
                                except:
                                    continue
                    if found:
                        break
                        
            if not found:
                display_name = "獨協大学前" if station == "松原団地" else station
                records.append({
                    "年度": year,
                    "駅名": display_name,
                    "路線": "東武伊勢崎線" if station not in ["杉戸高野台", "幸手", "南栗橋"] else "東武日光線",
                    "事業者": "東武鉄道",
                    "都県": "埼玉県",
                    "指標": "乗車人員",
                    "人数": None
                })
                print(f"✗ {display_name}: データなし")
                
    except Exception as e:
        print(f"{year}年度 エラー: {e}")

# 保存
tobu_df = pd.DataFrame(records)
tobu_df = tobu_df.sort_values(["年度", "路線", "駅名"]).reset_index(drop=True)

output_path = processed_dir / "tobu_isesaki_nikko_2000_2005.csv"
tobu_df.to_csv(output_path, index=False, encoding="utf-8-sig")

print(f"\n保存完了 → {output_path}")
print(f"総レコード数: {len(tobu_df)}")
print(tobu_df.groupby(["年度"])["人数"].count())
