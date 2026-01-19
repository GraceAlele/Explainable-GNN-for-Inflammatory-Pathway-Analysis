from importlib.resources import path
import pandas as pd
import networkx as nx


def load_ppi_from_tsv(path: str) -> nx.Graph:   
    
    """
    Load a protein–protein interaction graph from a TSV file.

    Expected columns:
    protein1, protein2
    """
    
    df = pd.read_csv(path, sep="\t")
  
    G = nx.Graph()
    for _, row in df.iterrows():
        G.add_edge(row["protein1"], row["protein2"])

    return G