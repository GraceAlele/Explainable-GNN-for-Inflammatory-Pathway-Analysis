import torch
from torch_geometric.utils import from_networkx
from src.data.ppi_loader import load_ppi_from_tsv
from src.data.omics_loader import load_phosphoproteomics


def build_real_ppi_graph(ppi_path: str):
    """
    Build a PyTorch Geometric graph from a real PPI network.
    """
    G = load_ppi_from_tsv(ppi_path)


    for node in G.nodes:
        G.nodes[node]["x"] = torch.tensor([1.0], dtype=torch.float)

    data = from_networkx(G)
    
    data.x = torch.stack([data.x[i] for i in range(len(data.x))])

    return data
