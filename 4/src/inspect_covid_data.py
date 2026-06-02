import csv

input_path = "data/raw/newly_confirmed_cases_daily.csv"

with open(input_path, encoding="utf-8-sig") as f: # ファイルを開く
    reader = csv.DictReader(f) # CSVの各行を辞書(dict)として読み込む
    rows = list(reader) # 全行をリスト化する
    fieldnames = reader.fieldnames # CSVのヘッダー行（列名）を取得

print("行数:", len(rows))
print("列数:", len(fieldnames))
print("列名:")
print(fieldnames)

print("先頭5行:")
for row in rows[:5]:
    print(row)
