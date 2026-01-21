import polars as pl
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report


def main():
    df = pl.read_parquet("../data/lending_club_cleaned.parquet")
    print(f"Wczytano {df.shape[0]} wierszy i {df.shape[1]} kolumn.")

    # 1. Zamieniamy cel (loan_status) na binarny: Fully Paid = 1, Charged Off = 0
    df = df.with_columns(
        pl.col("loan_status").map_elements(lambda x: 1 if x == "Fully Paid" else 0, return_dtype=pl.Int8).alias(
            "target")
    )

    # 2. Wybieramy tylko kilka kolumn numerycznych do testu, żeby nie bawić się teraz w czyszczenie tekstu
    features = ["loan_amnt", "int_rate", "annual_inc", "dti"]
    X = df.select(features).to_pandas()  # Większość modeli ML woli format Pandas/Numpy
    y = df.select("target").to_pandas()

    # Podział na dane treningowe i testowe (80/20)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("Trenuję model... (to może chwilę potrwać, ale M4 Pro jest szybki)")

    # Inicjalizacja i trening (używamy n_jobs=-1, żeby wykorzystać wszystkie rdzenie M4 Pro)
    model = RandomForestClassifier(n_estimators=100, max_depth=10, n_jobs=-1, random_state=42)
    model.fit(X_train, y_train.values.ravel())

    # Testowanie modelu
    y_pred = model.predict(X_test)

    print("\nWyniki modelu:")
    print(classification_report(y_test, y_pred))


if __name__ == "__main__":
    main()
