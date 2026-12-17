import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    try:
        assert isinstance(path, str), "path must be a string"
        assert path.strip(), "path is empty"
        dataset = pd.read_csv(path)
        print(f"Loading dataset of dimensions {dataset.shape}")
        return dataset
    except AssertionError as e:
        print(f"Error: {e}")
        return None
