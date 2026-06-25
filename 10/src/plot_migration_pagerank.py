from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd
import seaborn as sns


input_path = "data/processed/prefecture_migration_edges_2025.csv"
output_path = "reports/figures/migration_pagerank.png"

plt.rcParams["font.family"] = "Hiragino Sans"
sns.set_theme(style="whitegrid", font="Hiragino Sans")
Path("reports/figures").mkdir(parents=True, exist_ok=True)

edge_df = pd.read_csv(input_path)

G = nx.from_pandas_edgelist(
    edge_df,
    source="転出元",
    target="転入先",
    edge_attr="移動者数",
    create_using=nx.DiGraph,
)

pagerank = nx.pagerank(
    G,
    weight="移動者数",
)

pagerank_df = pd.DataFrame({
    "都道府県": list(pagerank.keys()),
    "PageRank": list(pagerank.values()),
})

top10_df = pagerank_df.nlargest(10, "PageRank")

fig, ax = plt.subplots(figsize=(7, 5))

sns.barplot(
    data=top10_df,
    x="PageRank",
    y="都道府県",
    color="steelblue",
    ax=ax,
)

ax.set_title("人口移動ネットワークのPageRank上位10都道府県（2025年）")
ax.set_xlabel("PageRank")
ax.set_ylabel("都道府県")

plt.tight_layout()
plt.savefig(output_path, dpi=150)

print("saved:", output_path)
