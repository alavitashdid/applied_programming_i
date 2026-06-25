import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from pathlib import Path

edge_df = pd.read_csv("data/processed/prefecture_migration_edges_2025.csv")

target_prefecture = "千葉県"
top_n = 7

outgoing_df = (
    edge_df[edge_df["転出元"] == target_prefecture]
    .nlargest(top_n, "移動者数")
)

incoming_df = (
    edge_df[edge_df["転入先"] == target_prefecture]
    .nlargest(top_n, "移動者数")
)

ego_edges_df = (
    pd.concat([outgoing_df, incoming_df])
    .drop_duplicates(["転出元", "転入先"])
)

ego_edges_df

ego_G = nx.from_pandas_edgelist(
    ego_edges_df,
    source="転出元",
    target="転入先",
    edge_attr="移動者数",
    create_using=nx.DiGraph,
)

pos = nx.spring_layout(
    ego_G,
    weight="移動者数",
    seed=42,
    k=1.5,
)

edge_colors = [
    "darkorange" if source == target_prefecture else "steelblue"
    for source, target in ego_G.edges()
]

edge_widths = [
    1
    + 5
    * ego_G[source][target]["移動者数"]
    / ego_edges_df["移動者数"].max()
    for source, target in ego_G.edges()
]

node_colors = [
    "crimson" if node == target_prefecture else "lightgray"
    for node in ego_G.nodes()
]

Path("../reports/figures").mkdir(parents=True, exist_ok=True)

fig, ax = plt.subplots(figsize=(9, 7))

nx.draw_networkx_nodes(
    ego_G,
    pos,
    node_color=node_colors,
    node_size=1600,
    edgecolors="black",
    ax=ax,
)

nx.draw_networkx_edges(
    ego_G,
    pos,
    edge_color=edge_colors,
    width=edge_widths,
    arrows=True,
    arrowsize=20,
    connectionstyle="arc3,rad=0.08",
    ax=ax,
)

nx.draw_networkx_labels(
    ego_G,
    pos,
    font_family="Hiragino Sans",
    font_size=10,
    ax=ax,
)

edge_labels = {
    (source, target): f"{data['移動者数']:,}"
    for source, target, data in ego_G.edges(data=True)
}

nx.draw_networkx_edge_labels(
    ego_G,
    pos,
    edge_labels=edge_labels,
    font_size=8,
    rotate=False,
    ax=ax,
)

ax.set_title("千葉県の人口移動ego network（2025年）")
ax.axis("off")

plt.tight_layout()
plt.savefig(
    "../reports/figures/chiba_migration_network.png",
    dpi=150,
)
plt.show()
