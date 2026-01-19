import pandas as pd


def load_phosphoproteomics(path):
    df = pd.read_csv(path)
    return dict(zip(df["protein"], df["phospho_activity"]))
