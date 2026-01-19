def intervene_on_edge(edge_mask, edge_id, value=0.0):
    """
    Simulates do(edge = value)
    """
    new_mask = edge_mask.clone()
    new_mask[edge_id] = value
    return new_mask
