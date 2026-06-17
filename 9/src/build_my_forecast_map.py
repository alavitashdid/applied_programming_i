#複数都道府県のJSON取得
import json
import requests
FORECAST_OFFICES = {
    "東京都": "130000",
    "埼玉県": "110000",
    "長野県": "200000",
    "新潟県": "150000",
    "広島県": "340000",
}
forecast_jsons = {}

for office_name, office_code in FORECAST_OFFICES.items():
    url = f"https://www.jma.go.jp/bosai/forecast/data/forecast/{office_code}.json"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    forecast_jsons[office_name] = data

    output_path = f"../data/raw/forecast_{office_code}.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("saved:", output_path)

for office_name, data in forecast_jsons.items():
    weekly_forecast = data[1]
    weather_series = weekly_forecast["timeSeries"][0]

#複数都道府県の週間予報を表にする
def build_weekly_weather_rows(data, office_name, office_code):
    weekly_forecast = data[1]
    weather_series = weekly_forecast["timeSeries"][0]
    rows = []

    for area in weather_series["areas"]:
        area_name = area["area"]["name"]
        area_code = area["area"]["code"]

        for i, forecast_time in enumerate(weather_series["timeDefines"]):
            pop_text = area["pops"][i]

            if pop_text == "":
                pop = None
            else:
                pop = int(pop_text)

            rows.append({
                "発表区域名": office_name,
                "発表区域コード": office_code,
                "発表機関": weekly_forecast["publishingOffice"],
                "発表時刻": weekly_forecast["reportDatetime"],
                "地域名": area_name,
                "地域コード": area_code,
                "予報時刻": forecast_time,
                "予報日": forecast_time[:10],
                "天気コード": area["weatherCodes"][i],
                "降水確率": pop,
                "信頼度": area["reliabilities"][i],
            })

    return rows

all_rows = []

for office_name, office_code in FORECAST_OFFICES.items():
    rows = build_weekly_weather_rows(
        forecast_jsons[office_name],
        office_name,
        office_code
    )
    all_rows.extend(rows)

multi_weather_df = pd.DataFrame(all_rows)


#複数都道府県の地図用データを作る
multi_source_df = multi_weather_df.dropna(subset=["降水確率"]).copy()
summary_rows = []

keys_df = multi_source_df[["発表区域名", "地域名"]].drop_duplicates()

for _, key_row in keys_df.iterrows():
    office_name = key_row["発表区域名"]
    area_name = key_row["地域名"]

    area_df = multi_source_df[
        (multi_source_df["発表区域名"] == office_name)
        & (multi_source_df["地域名"] == area_name)
    ]

    summary_rows.append({
        "発表区域名": office_name,
        "地域名": area_name,
        "予報日数": len(area_df),
        "平均降水確率": round(area_df["降水確率"].mean(), 1),
        "最大降水確率": area_df["降水確率"].max(),
        "信頼度A件数": (area_df["信頼度"] == "A").sum(),
    })


multi_summary_df = pd.DataFrame(summary_rows)

multi_summary_df.head()


multi_map_df = pd.merge(
    multi_summary_df,
    point_df,
    on=["発表区域名", "地域名"],
    how="left"
)

multi_map_df


missing_point_df = multi_map_df[multi_map_df["緯度"].isna()]

missing_point_df


multi_map_df.to_csv(
    "../data/processed/multi_pref_forecast_map_data.csv",
    index=False
)

fig = px.scatter_mapbox(  # ← scatter_map から scatter_mapbox に変更
    multi_map_df,
    lat="緯度",
    lon="経度",
    color="平均降水確率",
    size="最大降水確率",
    hover_name="地域名",
    hover_data=["発表区域名", "細分地域名", "アメダス地点名", "平均降水確率", "最大降水確率", "標高"],
    color_continuous_scale="viridis",
    zoom=5,
    height=650,
)

fig.update_layout(
    title="東京都・埼玉県・長野県・新潟県の週間予報：平均降水確率・最大降水確率",
    mapbox_style="open-street-map",  # ← map_style から mapbox_style に変更
)



# HTMLファイルへの保存
fig.write_html("../reports/figures/multi_pref_pop_map.html")

#標高の地図
multi_map_df[["標高"]].describe()

fig = px.scatter_mapbox(
    multi_map_df,        
    lat="緯度",          
    lon="経度",          
    color="標高",        
    size="標高",         
    hover_name="地域名",
    hover_data=["発表区域名", "細分地域名", "アメダス地点名", "標高", "平均降水確率"],
    color_continuous_scale="viridis",
    size_max=25,
    zoom=5,
    height=650,
)

fig.update_layout(
    title="アメダス地点の標高",
    mapbox_style="open-street-map", 
)

fig.show()

# HTMLファイルに保存
fig.write_html("../reports/figures/multi_pref_elevation_map.html")

print("saved: ../reports/figures/multi_pref_elevation_map.html")
