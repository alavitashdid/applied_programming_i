# 応用プログラミングI 第9回

- 氏名：アラヴィタシュディドシュディプト
- 学籍番号：SM24575

## 今日の目標

気象庁の天気予報JSONから地図用データを作成し，降水確率と標高を地図上に可視化する．

## 第9回 分析記録

- 元データ：
  - data/raw/jma_tokyo_forecast.json
  - 気象庁の天気予報JSON API
- 出典：気象庁ホームページ
- URL：https://www.jma.go.jp/bosai/forecast/data/forecast/130000.json など
- 観察用ノートブック：notebooks/map_visualization.ipynb（Gitでは管理しない）
- 予報地域・アメダス対応データ：data/processed/forecast_area_points.csv（気象庁JSONから作成）
- 作成するデータ：
  - data/processed/tokyo_weekly_weather_from_json.csv
  - data/processed/tokyo_forecast_map_data.csv
  - data/processed/multi_pref_weekly_weather.csv
  - data/processed/multi_pref_forecast_map_data.csv
- 作成するスクリプト：
  - src/build_my_forecast_map.py
- 出力する図：
  - reports/figures/tokyo_pop_map_check.html
  - reports/figures/multi_pref_pop_map.html
  - reports/figures/multi_pref_elevation_map.html
  - reports/figures/multi_pref_pop_elevation_map.html
  - reports/figures/my_forecast_pop_elevation_map.html
