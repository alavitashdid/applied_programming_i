import json
from urllib.request import urlopen

# 東京都の天気予報JSONのURLを指定
url = "https://www.jma.go.jp/bosai/forecast/data/forecast/130000.json"
# 保存先のパスを指定
output_path = "data/raw/jma_tokyo_forecast.json"

with urlopen(url) as response:
    data = json.load(response)

with open(output_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("url:", url)
print("saved:", output_path)
print("データ型:", type(data))
print("要素数:", len(data))
