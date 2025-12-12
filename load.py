import pandas as pd

def load_data(df: pd.DataFrame, output_path: str = "target.csv"):
    """
    Load phase: Save the transformed data to a CSV file.
    """
    try:
        df.to_csv(output_path, index=False)
        print(f" Transformed data successfully saved to '{output_path}'.")
    except Exception as e:
        print(f" Error while saving file: {e}")
