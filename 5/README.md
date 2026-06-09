# 応用プログラミングI 第5回

- 氏名：アラヴィタシュディドシュディプト
- 学籍番号：SM24575

## 今日の目標

API の基本的な仕組みを理解し，Python からデータを取得して保存する．

## ディレクトリ構成

- data/raw：生データを保存する
- data/processed：加工済みデータを保存する
- src：解析用コードを保存する

## API取得記録

- データ名：気象庁 天気予報JSON（東京都）
- 出典：気象庁ホームページ
- URL：https://www.jma.go.jp/bosai/forecast/data/forecast/130000.json
- 利用条件：公共データ利用規約（第1.0版）
- 取得日：2026年5月19日
- 地域コード：130000
- レスポンス形式：JSON
- 保存先：data/raw/jma_tokyo_forecast.json
- メモ：東京都の天気予報．取得時点によって結果が変わる．

## 第6回 前処理記録

- 元データ：data/raw/jma_tokyo_forecast.json
- 出典：気象庁ホームページ
- URL：https://www.jma.go.jp/bosai/forecast/data/forecast/130000.json
- 観察用ノートブック：notebooks/preprocessing1.ipynb（Gitでは管理しない）
- 前処理スクリプト：src/make_raw_weather_table.py，src/clean_weather_table.py
- 前処理内容：JSONから天気予報の表を作成し，型変換と文字列整理を行う
- 中間データ：data/raw/jma_tokyo_weather_raw_table.csv
- 前処理後データ：data/processed/jma_tokyo_weather_clean.csv

## 第7回 前処理記録

- 元データ：data/raw/jma_tokyo_forecast.json
- 第6回で作成したデータ：data/processed/jma_tokyo_weather_clean.csv
- 出典：気象庁ホームページ
- URL：https://www.jma.go.jp/bosai/forecast/data/forecast/130000.json
- 観察用ノートブック：notebooks/preprocessing2.ipynb（Gitでは管理しない）
- 前処理スクリプト：
  - src/make_raw_pop_table.py
  - src/join_weather_pop.py
  - src/build_analysis_table.py
- 前処理内容：
  - 降水確率表を作成する
  - 天気表と降水確率表を結合する
  - 日付列と天気カテゴリを作成する
- 前処理後データ：data/processed/jma_tokyo_weather_pop_clean.csv
- 注意：気温データは地点名で提供されるため，天気表とは別表として扱う

## 第8回 可視化記録

- 元データ：data/raw/jma_tokyo_forecast.json
- 出典：気象庁ホームページ
- URL：https://www.jma.go.jp/bosai/forecast/data/forecast/130000.json
- 観察用ノートブック：notebooks/visualization.ipynb（Gitでは管理しない）
- 週間予報の前処理・集計スクリプト：src/build_weekly_forecast_tables.py
- 可視化スクリプト：
  - src/plot_weekly_pop.py
  - src/plot_weekly_temperature.py
  - src/write_visualization_comment.py
- 週間予報データ・集計データ：
  - data/processed/jma_tokyo_weekly_weather.csv
  - data/processed/jma_tokyo_weekly_temperature.csv
  - data/processed/jma_tokyo_weekly_weather_summary.csv
  - data/processed/jma_tokyo_weekly_temperature_summary.csv
- 出力した図：
  - reports/figures/weekly_pop_by_area.png
  - reports/figures/weekly_temperature_tokyo.png
- 可視化の目的：
  - 地域別に週間の降水確率の変化を確認する
  - 東京の最低気温と最高気温の変化を確認する
