import json

input_path = "data/raw/jma_tokyo_forecast.json"

with open(input_path, encoding="utf-8") as f:
    data = json.load(f)

first = data[0]
print("最初の要素のキー:", first.keys())
print("発表機関:", first["publishingOffice"])
print("発表時刻:", first["reportDatetime"])

time_series = first["timeSeries"]
print("timeSeries[0]のキー:", time_series[0].keys())
print("予報時刻:", time_series[0]["timeDefines"])

area = time_series[0]["areas"][0]
print("地域:", area["area"])
print("天気:", area["weathers"])
print("風:", area["winds"])
