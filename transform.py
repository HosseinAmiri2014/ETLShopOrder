import pandas as pd
from sklearn.preprocessing import KBinsDiscretizer, LabelEncoder, StandardScaler

def prepare_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Transform phase: Clean, transform, and prepare data for loading.
    """
    df = df.copy()

    # 0) Remove completely empty rows
    before_rows = len(df)
    df = df.dropna(how='all')
    after_rows = len(df)
    print(f" Removed {before_rows - after_rows} completely empty rows.")

    # 1) Remove duplicate rows
    before_rows = len(df)
    df = df.drop_duplicates()
    after_rows = len(df)
    print(f" Removed {before_rows - after_rows} duplicate rows.")

    # 2) Fill missing values for textual columns using mode() safely
    if 'Color' in df.columns:
        color_mode = df['Color'].mode(dropna=True)
        df['Color'] = df['Color'].fillna(color_mode.iat[0] if not color_mode.empty else 'Unknown')

    if 'Product' in df.columns:
        product_mode = df['Product'].mode(dropna=True)
        df['Product'] = df['Product'].fillna(product_mode.iat[0] if not product_mode.empty else 'Unknown')

    if 'IsAvailable' in df.columns:
        avail_mode = df['IsAvailable'].mode(dropna=True)
        df['IsAvailable'] = df['IsAvailable'].fillna(avail_mode.iat[0] if not avail_mode.empty else 'No')

    # 3) Convert noisy string values in numeric columns, then fill missing values using Series statistics
    numeric_columns = ['Quantity', 'PurchaseAmount', 'Weight']
    for col in numeric_columns:
        if col in df.columns:
            # 3.a) extract numeric part from strings (if any) and coerce to numeric
            extracted = df[col].astype(str).str.extract(r'(\d+\.?\d*)')[0]
            numeric_series = pd.to_numeric(extracted, errors='coerce')

            # 3.b) compute a sensible fill value from the numeric series (no numeric_only param here)
            if col == 'Quantity':
                fill_value = numeric_series.median() if numeric_series.notna().any() else 0.0
            else:  # PurchaseAmount, Weight -> use mean
                fill_value = numeric_series.mean() if numeric_series.notna().any() else 0.0

            # 3.c) assign back: first the numeric series, then fill missing with the statistic
            df[col] = numeric_series.fillna(fill_value)

    # 4) Discretize numeric column PurchaseAmount (if exists)
    if 'PurchaseAmount' in df.columns:
        # KBinsDiscretizer expects 2D array-like
        kbins = KBinsDiscretizer(n_bins=4, encode='ordinal', strategy='quantile')
        # ensure no NaN remains and shape is correct
        purchase_vals = df[['PurchaseAmount']].to_numpy()
        df['PurchaseAmount_Binned'] = kbins.fit_transform(purchase_vals)

    # 5) Encode categorical columns using LabelEncoder
    label_encoders = {}
    categorical_cols = ['CustomerName', 'Product', 'Color', 'IsAvailable']
    for col in categorical_cols:
        if col in df.columns:
            le = LabelEncoder()
            df[col] = le.fit_transform(df[col].astype(str))
            label_encoders[col] = le

    # 6) Normalize numeric data using StandardScaler

    
    numeric_cols_to_scale = [col for col in ['Quantity', 'PurchaseAmount', 'Weight', 'PurchaseAmount_Binned', 'Color', 'IsAvailable', 'Product'] if col in df.columns]
    if numeric_cols_to_scale:
        scaler = StandardScaler()
        df[numeric_cols_to_scale] = scaler.fit_transform(df[numeric_cols_to_scale])

    print(" Data successfully cleaned, transformed, and prepared.")
    return df

    
def drop_column(df, columns):
    for col in columns:
        df.drop(col, axis=1, inplace=True)
    return df
