import torch
from torch.optim import Adam

from src.data.ppi_dataset import build_real_ppi_graph, build_synthetic_ppi_graph
from src.models.causal_gnn import CausalGNN


def train():
    device = torch.device("cpu")

    data = build_real_ppi_graph(
    "data/raw/string_ppi_subset.tsv",
    "data/processed/phosphoproteomics.csv"
    )
    
    # PyG requires a batch vector (even for one graph)
    data.batch = torch.zeros(data.num_nodes, dtype=torch.long)

    # Model
    model = CausalGNN(
        in_channels=data.num_node_features,
        hidden_channels=16,
        out_channels=1
    ).to(device)

    optimizer = Adam(model.parameters(), lr=0.01)

    model.train()
    for epoch in range(1, 51):
        optimizer.zero_grad()

        output = model(data.x, data.edge_index, data.batch)

        # Dummy target: inflammation intensity
        target = torch.tensor([[1.0]], device=device)

        loss = torch.nn.functional.mse_loss(output, target)
        loss.backward()
        optimizer.step()

        if epoch % 10 == 0:
            print(f"Epoch {epoch:03d} | Loss: {loss.item():.4f}")

    # Save checkpoint
    torch.save(model.state_dict(), "artifacts/checkpoints/causal_gnn.pt")
    print("Checkpoint saved.")


if __name__ == "__main__":
    train()
