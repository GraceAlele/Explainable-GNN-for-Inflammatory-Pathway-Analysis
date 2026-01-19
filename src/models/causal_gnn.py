import torch
import torch.nn.functional as F
import torch.nn as nn
from torch.nn import Linear
from torch_geometric.nn import GCNConv, global_mean_pool
import networkx as nx
from torch_geometric.data import Data
from torch_geometric.utils import from_networkx


class CausalGNN(torch.nn.Module):
    def __init__(self, in_channels, hidden_channels, out_channels):
        super().__init__()

        self.edge_mask = torch.nn.Parameter(torch.ones(num_edges))

        self.conv1 = GCNConv(in_channels, hidden_channels)
        self.conv2 = GCNConv(hidden_channels, hidden_channels)
        
        self.readout = global_mean_pool
        self.classifier = nn.Linear(hidden_channels, out_channels)

    def forward(self, data):
        
        """
        data: torch_geometric.data.Data
        Expected attributes:
            - x           [num_nodes, in_channels]
            - edge_index  [2, num_edges]
            - batch       [num_nodes] (optional)
        """
        x, edge_index = data.x, data.edge_index
        masked_edge_index = edge_index
        
        # If batch is missing, assume single graph
        batch = getattr(
            data, 
            'batch',
            torch.zeros(x.size(0), dtype=torch.long, device=x.device),
        )
        
        # message passing
        x = self.conv1(x, edge_index)
        x = F.relu(x)

        x = self.conv2(x, edge_index)
        x = F.relu(x)

        # Graph-level embedding
        g = self(x, batch)

        # Output
        out = self.classifier(g)

        return out
    
    
def build_synthetic_ppi_graph():
    """
    Builds a small synthetic PPI graph with node features
    """
    
    # Create a toy PPI graph
    G = nx.Graph()
    
    # Example proteins (nodes)
    proteins = [
        "TNF",
        "TNFR1",
        "JAK1",
        "STAT3",
        "NFkB"
    ]
    
    G.add_nodes_from(proteins)
    
    # Example interactions (edges)
    edges = [
        ("TNF", "TNFR1"),
        ("TNFR1", "NFkB"),
        ("TNFR1", "JAK1"),
        ("JAK1", "STAT3"),
        ("STAT3", "NFkB"),
    ]
    
    G.add_edges_from(edges)
    
    # Add node features (toy: random biological signals)
    for node in G.nodes:
        G.nodes[node]["x"] = torch.randn(8)  # 8-dim feature vector
        
    # Convert to PyG Data object
    data = from_networkx(G)
    
    # Stack node features correctly
    data.x = torch.stack([data.x[i] for i in range(len(data.x))])
    
    return data