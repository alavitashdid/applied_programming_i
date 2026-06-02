from urllib.request import urlretrieve

url = "https://covid19.mhlw.go.jp/public/opendata/newly_confirmed_cases_daily.csv"
output_path = "data/raw/newly_confirmed_cases_daily.csv"

urlretrieve(url, output_path)

print("saved:", output_path)
