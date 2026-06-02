import csv
import json

input_path = "../data/raw/jma_tokyo_forecast.json"
output_path = "../data/raw/jma_tokyo_weather_raw_table.csv"

with open(input_path, encoding="utf-8") as f:
    data = json.load(f)

forecast = data[0]
office = forecast["publishingOffice"]
report_datetime = forecast["reportDatetime"]

weather_series = forecast["timeSeries"][0]
time_defines = weather_series["timeDefines"]

rows_out = []

rows_out = []

for area in weather_series["areas"]:
    area_name = area["area"]["name"]
    area_code = area["area"]["code"]

    for i, time in enumerate(time_defines):
        rows_out.append({
            "発表機関": office,
            "発表時刻": report_datetime,
            "地域名": area_name,
            "地域コード": area_code,
            "予報時刻": time,
            "天気コード": area["weatherCodes"][i],
            "天気": area["weathers"][i],
            "風": area["winds"][i],
            "波": area["waves"][i]
        })

print("作成した行数:", len(rows_out))
rows_out[:3] #始め3行のみ表示

fieldnames = [
    "発表機関", "発表時刻", "地域名", "地域コード", "予報時刻",
    "天気コード", "天気", "風", "波"
]

with open(output_path, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames) #辞書を CSV に変換するものとする
    writer.writeheader() #ヘッダを書き込む
    writer.writerows(rows_out) #rows_out内の辞書をヘッダを参照しながら書き込む

print("saved:", output_path)
print("rows:", len(rows_out))
