import pandas as pd

def extract_data(file_path: str) -> pd.DataFrame:
    """
    Extract phase: Read data from a CSV file.
    """
    try:
        df = pd.read_csv(file_path)
        print(" Data successfully extracted from CSV file.")
        return df
    except Exception as e:
        print(f" Error while reading file: {e}")
        return pd.DataFrame()
