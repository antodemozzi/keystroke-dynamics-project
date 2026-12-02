import pandas as pd

# Carica i tre file CSV.
files = {
    "demographics": pd.read_csv(r"Data\demographics.csv"),
    "fixed-text": pd.read_csv(r"Data\fixed-text.csv"),
    "free-text": pd.read_csv(r"Data\free-text.csv"),
}

# Controlla colonne, utenti unici, valori NaN e possibili timestamp.
user_ids = {}
for name, data in files.items():
    print(f"\n{name}")
    print("Colonne:", data.columns.tolist())

    user_ids[name] = set(data["participant"].dropna())
    print("Utenti unici:", len(user_ids[name]))

    nulls = data.isna().sum()
    print("NaN per colonna:", nulls[nulls > 0].to_dict() or "nessuno")

    # Cerca colonne con nomi da timestamp; "total time" è una durata, non una data.
    timestamp_cols = [
        col for col in data.columns
        if "timestamp" in col.lower() or "datetime" in col.lower()
        or "date" in col.lower() or col.lower().endswith("_at")
    ]
    if timestamp_cols:
        for col in timestamp_cols:
            values = data[col].dropna().astype(str)
            parsed = pd.to_datetime(values, errors="coerce")
            print(f"Timestamp {col}: esempi {values.head(3).tolist()}, non validi {parsed.isna().sum()}")
    else:
        print("Timestamp: nessuna colonna trovata")

# Confronta gli ID presenti in tutti e tre i file con quelli non condivisi.
common_ids = set.intersection(*user_ids.values())
print("\nID presenti in tutti e tre i file:", len(common_ids))
for name, ids in user_ids.items():
    print(f"ID non condivisi in {name}:", sorted(ids - common_ids))

