from importlib.resources import path
import polars as pl
import pandas as pd
import kagglehub

def main():

    # Download latest version
    path = kagglehub.dataset_download("wordsforthewise/lending-club")

    print("Path to dataset files:", path)

    file_path = path + "/accepted_2007_to_2018Q4.csv"
    df = pl.scan_csv(file_path, low_memory=True, ignore_errors=True)

    df_clean = (
        df
        .filter(
            pl.col("loan_status").is_in(["Fully Paid", "Charged Off"])
        )
        .drop_nulls(subset=["annual_inc", "dti", "loan_status"])
    )

    output_file = "./data/lending_club_cleaned.parquet"
    df_clean.collect().write_parquet(output_file)

    print("Data cleaned and saved to:", output_file)
    print()

if __name__ == "__main__":
    main()
    
    df = pd.read_parquet("./data/lending_club_cleaned.parquet")

    print(len(df))
    print(len(df.columns))