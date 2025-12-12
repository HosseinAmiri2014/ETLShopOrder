from extraction import extract_data
from transform import prepare_data, drop_column
from load import load_data

def main():
    input_path = "orders.csv"
    output_path = "target.csv"

    # Step 1: Extract data
    df = extract_data(input_path)

    # Step 2: Transform data 
    drop_column(df, columns=['CustomerName', 'PurchaseDate'])
    df_prepared = prepare_data(df)
   

    # Step 3: Load data
    load_data(df_prepared, output_path)
    


if __name__ == "__main__":
    main()
