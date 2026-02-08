import polars as pl
import pandas as pd

def main():
    file_path = "../data/accepted_2007_to_2018Q4.csv"
    df = pl.scan_csv(file_path, low_memory=True, ignore_errors=True)

    df_clean = (
        df
        .filter(
            pl.col("loan_status").is_in(["Fully Paid", "Charged Off"])
        )
        .drop_nulls(subset=["annual_inc", "dti", "loan_status"])
    )

    output_file = "../data/lending_club_cleaned.parquet"
    df_clean.collect().write_parquet(output_file)

if __name__ == "__main__":
    df = pd.read_parquet("./data/lending_club_cleaned.parquet")

    print(len(df))
    print(len(df.columns))