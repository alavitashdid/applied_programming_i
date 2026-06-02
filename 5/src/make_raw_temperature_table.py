import csv
import json

input_path = "../data/raw/jma_tokyo_forecast.json"
output_path = "../data/raw/jma_tokyo_temperature_raw_table.csv"

with open(input_path, encoding="utf-8") as f:
    data = json.load(f)

forecast = data[0]
temp_series = forecast["timeSeries"][2]

rows_out = []

# 共通の発表機関と発表時刻を取得（元データの構成に合わせて適宜修正してください）
publishing_office = forecast.get("publishingOffice", "気象庁")
report_datetime = forecast.get("reportDatetime", "")

# 予報時刻のリストを取得
time_defines = temp_series["timeDefines"]

# 各地点のデータをループ処理
for area_data in temp_series["areas"]:
    area_name = area_data["area"]["name"]
    area_code = area_data["area"]["code"]
    temps = area_data["temps"]  # 気温のリスト（文字列のリストになっています）

    # 予報時刻と気温はインデックス（位置）が対応しているので、zipで同時に回す
    for time_define, temp in zip(time_defines, temps):
        rows_out.append({
            "発表機関": publishing_office,
            "発表時刻": report_datetime,
            "地点名":   area_name,
            "地点コード": area_code,
            "予報時刻": time_define,
            "気温":     int(temp) if temp not in {"", "NA", "N/A", "null", "-"} else ""
        })

fieldnames = ["発表機関", "発表時刻", "地点名", "地点コード", "予報時刻", "気温"]

with open(output_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows_out)

print("saved:", output_path)
print("rows:", len(rows_out))
