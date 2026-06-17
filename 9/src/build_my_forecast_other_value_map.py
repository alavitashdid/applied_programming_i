
import json
import os
import pandas as pd
import plotly.express as px
import requests


def main():

    print("--- 処理を開始します ---")

    FORECAST_OFFICES = {
        "東京都": "130000",
        "埼玉県": "110000",
        "長野県": "200000",
        "新潟県": "150000",
        "広島県": "340000",
    }

    forecast_jsons = {}

    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.abspath(os.path.join(current_dir, ".."))

    raw_dir = os.path.join(base_dir, "data", "raw")
    processed_dir = os.path.join(base_dir, "data", "processed")
    figures_dir = os.path.join(base_dir, "reports", "figures")

    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(processed_dir, exist_ok=True)
    os.makedirs(figures_dir, exist_ok=True)


    for office_name, office_code in FORECAST_OFFICES.items():

        url = f"https://www.jma.go.jp/bosai/forecast/data/forecast/{office_code}.json"

        response = requests.get(url)
        response.raise_for_status()

        data = response.json()

        forecast_jsons[office_name] = data

        output_path = os.path.join(
            raw_dir,
            f"forecast_{office_code}.json"
        )

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print("saved:", output_path)


    print("アメダス地点データを取得中...")

    amedas_url = "https://www.jma.go.jp/bosai/amedas/const/amedastable.json"

    amedas_res = requests.get(amedas_url)
    amedas_res.raise_for_status()

    amedas_data = amedas_res.json()


    point_rows = []

    for amedas_code, info in amedas_data.items():

        if not isinstance(info, dict):
            continue

        lat_list = info.get("lat", [None, None])
        lon_list = info.get("lon", [None, None])

        lat = (
            lat_list[0] + lat_list[1] / 60.0
            if lat_list[0] is not None and lat_list[1] is not None
            else None
        )

        lon = (
            lon_list[0] + lon_list[1] / 60.0
            if lon_list[0] is not None and lon_list[1] is not None
            else None
        )

        elems = info.get("elems", {})

        elevation = (
            elems.get("elevation", 0)
            if isinstance(elems, dict)
            else 0
        )

        point_rows.append({
            "地域名": info.get("kjName"),
            "アメダス地点名": info.get("kjName"),
            "細分地域名": info.get("group"),
            "緯度": lat,
            "経度": lon,
            "標高": elevation
        })


    point_df = pd.DataFrame(point_rows)


    def build_weekly_weather_rows(data, office_name, office_code):

        weekly_forecast = data[1]

        weather_series = weekly_forecast["timeSeries"][0]

        rows = []

        for area in weather_series["areas"]:

            area_name = area["area"]["name"]
            area_code = area["area"]["code"]

            for i, forecast_time in enumerate(
                weather_series["timeDefines"]
            ):

                pops = area.get("pops", [])

                if i < len(pops):

                    pop_text = pops[i]

                    pop = (
                        None
                        if pop_text == ""
                        else int(pop_text)
                    )

                else:
                    pop = None


                rows.append({
                    "発表区域名": office_name,
                    "発表区域コード": office_code,
                    "発表機関": weekly_forecast["publishingOffice"],
                    "発表時刻": weekly_forecast["reportDatetime"],
                    "地域名": area_name,
                    "地域コード": area_code,
                    "予報時刻": forecast_time,
                    "予報日": forecast_time[:10],
                    "天気コード": (
                        area["weatherCodes"][i]
                        if i < len(area["weatherCodes"])
                        else None
                    ),
                    "降水確率": pop,
                    "信頼度": (
                        area["reliabilities"][i]
                        if i < len(area["reliabilities"])
                        else None
                    )
                })

        return rows



    all_rows = []

    for office_name, office_code in FORECAST_OFFICES.items():

        all_rows.extend(
            build_weekly_weather_rows(
                forecast_jsons[office_name],
                office_name,
                office_code
            )
        )


    multi_weather_df = pd.DataFrame(all_rows)

    multi_source_df = multi_weather_df.dropna(
        subset=["降水確率"]
    ).copy()


    summary_rows = []

    keys_df = (
        multi_source_df[
            ["発表区域名", "地域名"]
        ]
        .drop_duplicates()
    )


    for _, key_row in keys_df.iterrows():

        office_name = key_row["発表区域名"]
        area_name = key_row["地域名"]

        area_df = multi_source_df[
            (multi_source_df["発表区域名"] == office_name)
            &
            (multi_source_df["地域名"] == area_name)
        ]

        summary_rows.append({
            "発表区域名": office_name,
            "地域名": area_name,
            "予報日数": len(area_df),
            "平均降水確率": round(
                area_df["降水確率"].mean(),
                1
            ),
            "最大降水確率": area_df["降水確率"].max(),
            "信頼度A件数": (
                area_df["信頼度"] == "A"
            ).sum()
        })


    multi_summary_df = pd.DataFrame(summary_rows)


    multi_map_df = pd.merge(
        multi_summary_df,
        point_df,
        on="地域名",
        how="left"
    )


    csv_output_path = os.path.join(
        processed_dir,
        "multi_pref_forecast_map_data.csv"
    )

    multi_map_df.to_csv(
        csv_output_path,
        index=False
    )


    fig1 = px.scatter_map(
        multi_map_df,
        lat="緯度",
        lon="経度",
        color="平均降水確率",
        size="最大降水確率",
        hover_name="地域名",
        hover_data=[
            "発表区域名",
            "細分地域名",
            "アメダス地点名",
            "平均降水確率",
            "最大降水確率",
            "標高"
        ],
        color_continuous_scale="viridis",
        zoom=5,
        height=650
    )


    fig1.update_layout(
        title="5都県の週間予報：平均降水確率・最大降水確率",
        map_style="open-street-map"
    )


    fig1.write_html(
        os.path.join(
            figures_dir,
            "multi_pref_pop_map.html"
        )
    )


    fig2 = px.scatter_map(
        multi_map_df,
        lat="緯度",
        lon="経度",
        color="最大降水確率",
        size="最大降水確率",
        hover_name="地域名",
        hover_data=[
            "発表区域名",
            "細分地域名",
            "アメダス地点名",
            "標高",
            "最大降水確率",
            "平均降水確率"
        ],
        color_continuous_scale="viridis",
        size_max=25,
        zoom=5,
        height=650
    )


    fig2.update_layout(
        title="5都県の週間予報：最大降水確率",
        map_style="open-street-map"
    )


    html_output_path = os.path.join(
        figures_dir,
        "my_forecast_pop_elevation_map.html"
    )


    fig2.write_html(html_output_path)


    print(
        f"SUCCESS: {html_output_path} を作成しました。"
    )

    print("--- 全ての処理が正常に終了しました ---")


if __name__ == "__main__":
    main()
