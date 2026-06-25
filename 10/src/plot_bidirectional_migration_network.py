import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from pathlib import Path

edge_df = pd.read_csv("data/processed/prefecture_migration_edges_2025.csv")

pair_df = edge_df.copy()

pair_names = pair_df.apply(
    lambda row: sorted([row["転出元"], row["転入先"]]),
    axis=1,
    result_type="expand",
)

pair_df[["都道府県1", "都道府県2"]] = pair_names

undirected_edge_df = (
    pair_df
    .groupby(["都道府県1", "都道府県2"], as_index=False)["移動者数"]
    .sum()
    .rename(columns={"移動者数": "双方向移動者数"})
)

print("都道府県ペア数:", len(undirected_edge_df))
undirected_edge_df.nlargest(20, "双方向移動者数")

undirected_G = nx.from_pandas_edgelist(
    undirected_edge_df,
    source="都道府県1",
    target="都道府県2",
    edge_attr="双方向移動者数",
    create_using=nx.Graph,
)

print("ノード数:", undirected_G.number_of_nodes())
print("エッジ数:", undirected_G.number_of_edges())

display_edges_df = undirected_edge_df.nlargest(20, "双方向移動者数")

#グラフの作成
community_plot_G = nx.from_pandas_edgelist(
    display_edges_df,
    source="都道府県1",
    target="都道府県2",
    edge_attr="双方向移動者数",
    create_using=nx.Graph,
)

# 3. 配置計算（対象を community_plot_G に変更）
pos = nx.spring_layout(
    community_plot_G,
    weight="双方向移動者数",
    seed=42,
    k=1.2,
)

edge_widths = [ 
    0.5 
    + 4 
    * community_plot_G[source][target]["双方向移動者数"] 
    / display_edges_df["双方向移動者数"].max() 
    for source, target in community_plot_G.edges() 
] 

Path("../reports/figures").mkdir(parents=True, exist_ok=True) 

fig, ax = plt.subplots(figsize=(12, 10)) 

nodes = list(community_plot_G.nodes()) 

node_colors = ["skyblue"] * len(nodes)

nx.draw_networkx_nodes( 
    community_plot_G, 
    pos, 
    node_color=node_colors, 
    node_size=750, 
    edgecolors="black", 
    ax=ax, 
) 

nx.draw_networkx_edges( 
    community_plot_G, 
    pos, 
    width=edge_widths, 
    alpha=0.4, 
    edge_color="gray", 
    ax=ax, 
) 

nx.draw_networkx_labels( 
    community_plot_G, 
    pos, 
    font_family="Hiragino Sans", 
    font_size=8, 
    ax=ax, 
) 

ax.set_title("都道府県間人口移動ネットワークのクラスター（2025年）") 
ax.axis("off") 

plt.tight_layout() 
plt.savefig( 
    "../reports/figures/migration_communities.png", 
    dpi=150, 
) 
plt.show()
