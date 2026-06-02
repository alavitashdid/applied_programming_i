import json

input_path = "data/raw/jma_tokyo_forecast.json"

with open(input_path, encoding="utf-8") as f:
    data = json.load(f)

first = data[0]

time_series = first["timeSeries"]

area = time_series[2]["areas"][0]
print("地域:", area["area"])
print("気温リスト:", area["temps"])
print("明日の最高気温:", area["temps"][1])

