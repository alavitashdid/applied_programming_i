import pandas as pd
import json
import plotly.graph_objects as go
import os

with open('data/processed/japan_prefectures.geojson', 'r', encoding='utf-8') as f:
    geojson = json.load(f)

df_coords = pd.read_csv('data/processed/prefecture_capital_coordinates.csv')

migration_top40 = pd.DataFrame({
    'origin': ['東京都', '東京都', '大阪府'], 
    'dest': ['北海道', '大阪府', '福岡県'],
    'count': [50000, 30000, 20000]
})

fig = go.Figure()

fig.add_trace(go.Choroplethmap(
    geojson=geojson,
    locations=df_coords['都道府県'],
    z=[0]*len(df_coords),
    featureidkey="properties.nam_ja",
    colorscale=[[0, 'white'], [1, 'white']],
    showscale=False,
    marker=dict(line=dict(color='black', width=1)),
    hoverinfo='skip'
))

for i, row in migration_top40.iterrows():
    o = df_coords[df_coords['都道府県'] == row['origin']].iloc[0]
    d = df_coords[df_coords['都道府県'] == row['dest']].iloc[0]
    
    fig.add_trace(go.Scattermap(
        lon=[o['経度'], d['経度']], lat=[o['緯度'], d['緯度']],
        mode='lines',
        line=dict(width=row['count']/5000, color='red'),
        hoverinfo='text',
        text=f"{row['origin']} → {row['dest']}: {row['count']}人"
    ))

fig.add_trace(go.Scattermap(
    lon=df_coords['経度'], lat=df_coords['緯度'],
    mode='markers',
    marker=dict(size=10, color='blue'),
    text=df_coords['都道府県'],
    hoverinfo='text'
))

fig.update_layout(
    map=dict(
        style="carto-positron",
        center=dict(lat=37, lon=138),
        zoom=4
    ),
    margin={"r":0,"t":0,"l":0,"b":0},
    showlegend=False
)

os.makedirs('reports/figures', exist_ok=True)
fig.write_html('reports/figures/migration_network_map.html')
