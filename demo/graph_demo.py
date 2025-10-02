#!/usr/bin/env python3
"""
graph_demo.py – lataa demo/seed.yaml ja piirtää graafin NetworkX:llä
"""

import yaml
import networkx as nx
import matplotlib.pyplot as plt

# Lataa seed.yaml
with open("demo/seed.yaml") as f:
    data = yaml.safe_load(f)

G = nx.DiGraph()

# Lisää nodet
for n in data["nodes"]:
    G.add_node(n["id"], type=n["type"], label=n["label"])

# Lisää edget
for e in data["edges"]:
    G.add_edge(e["src"], e["dst"], type=e["type"])

print(f"Nodes: {len(G.nodes())}, Edges: {len(G.edges())}")

# Piirrä yksinkertainen visualisointi
pos = nx.spring_layout(G, seed=42, k=1.5, iterations=200)
#nx.draw(G, pos, with_labels=True, node_size=500, node_color="lightblue")
nx.draw(
    G, pos,
    with_labels=True,
    node_size=2000,   # suuremmat solmut
    node_color="lightblue",
    font_size=8,      # pienempi fontti
    font_weight="bold"
)

edge_labels = nx.get_edge_attributes(G, 'type')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

plt.show()
