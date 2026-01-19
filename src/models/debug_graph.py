from src.data.ppi_dataset import build_ppi_graph

# Make sure this path is correct relative to where you run the script
data = build_ppi_graph("data/raw/ppi_subset.tsv")

print("Graph Data Object:", data)
print("Nodes:", data.num_nodes)
print("Edges:", data.num_edges)
print("Node Features Shape:", data.x.shape)