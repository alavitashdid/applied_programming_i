# 応用プログラミングI 第4回

- 氏名：アラヴィ タシュディド シュディプト
- 学籍番号：SM24575

## 今日の目標

オープンデータの取得条件を確認し，データ本体と取得記録を整理して保存する．

- 出典：厚生労働省「新型コロナウイルス感染症 オープンデータ」
- URL：https://www.mhlw.go.jp/stf/covid-19/open-data.html
- 取得日：2026年5月12日

## ディレクトリ構成

- data/raw：未加工の外部データをダウンロードし、それを保存するフォルダ
- data/processed：加工データを格納するフォルダ
- src：加工に用いるフォルダを確認するフォルダ

## データ取得記録

- データ名：新規陽性者数の推移（日別）
- 出典：厚生労働省「新型コロナウイルス感染症 オープンデータ」
- URL：https://covid19.mhlw.go.jp/public/opendata/newly_confirmed_cases_daily.csv
- ライセンス：公共データ利用規約（PDL1.0）
- 取得日：2026年5月12日
- データ形式：csv
- 保存先：data/raw/newly_confirmed_cases_daily.csv
- メモ：全国および都道府県別の日次データ
