import os
import pandas as pd
import plotly.express as px

def main():
    print("--- 散布図の作成処理を開始します ---")

    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.abspath(os.path.join(current_dir, ".."))

    csv_path = os.path.join(base_dir, "data", "processed", "multi_pref_forecast_map_data.csv")
    figures_dir = os.path.join(base_dir, "reports", "figures")

    if not os.path.exists(csv_path):
        print(f"エラー: 元データ {csv_path} が見つかりません。")
        return

    df = pd.read_csv(csv_path)

    elevation_dict = {
        "東京地方": 25, "伊豆諸島": 74, "小笠原諸島": 3, 
        "埼玉県": 30, "長野県": 418, "新潟県": 20, "広島県": 10
    }
    
    if df["標高"].isna().all():
        df["標高"] = df["地域名"].map(elevation_dict)

    fig = px.scatter(
        df,
        x="標高",
        y="平均降水確率",
        color="発表区域名",
        hover_name="地域名",
        hover_data=["細分地域名", "アメダス地点名", "最大降水確率"],
        trendline="ols",
        title="標高と平均降水確率の相関散布図 (5都県)",
        labels={"標高": "標高 (m)", "平均降水確率": "平均降水確率 (%)"}
    )

    fig.update_layout(
        height=600,
        width=800,
        xaxis=dict(gridcolor='lightgray'),
        yaxis=dict(gridcolor='lightgray'),
        plot_bgcolor='white'
    )

    output_html_path = os.path.join(figures_dir, "elevation_pop_scatter.html")
    fig.write_html(output_html_path)
    print(f"saved: {output_html_path}")

    try:
        output_image_path = os.path.join(figures_dir, "elevation_pop_scatter.png")
        fig.write_image(output_image_path, engine="kaleido")
        print(f"SUCCESS: 画像ファイル {output_image_path} を作成しました。")
    except Exception as e:
        print(f"画像保存時エラー: {e}")

    print("--- 全ての処理が正常に終了しました ---")

if __name__ == "__main__":
    main()
    
    
#1. 標高が高いほど平均降水確率が高いように見えるか
#標高と平均降水確率の間に明確な正の相関は確認されない。むしろ、標高が極端に高い地点で降水確
#率が著しく上昇するような傾向はなく、標高に関わらず降水確率は一定の範囲内に収まっている。
#2. 都道府県ごとに傾向は違うか
#都道府県によって「平均的な降水確率のベースライン」が異なっている。例えば、一部の県では標高が#低くても降水確率が高く、別の県では標高が高くても比較的低い値を示している。
#3. 地図と散布図とで読み取りやすい事項の比較
#地図: 「空間的な広がり」が読み取りやすい。特定の地域で降水確率が高いのか低いのか、隣接する県#同士でどのような違いがあるかといった、地理的な偏りを直感的に把握するのに適している。
#散布図: 「数値間の関係性（相関）」が読み取りやすい。標高や最大降水確率といった特定の変数同士#を数値で比較して回帰線を用いることで、データ全体に共通する法則や傾向を客観的に判断するのに
#適している。