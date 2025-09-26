import sqlite3
import pandas as pd

DB_PATH = "./db/urbanvoice.db"

def check_missing_and_duplicates(df, table_name, keys=None):
    print(f"\n--- {table_name.upper()} ---")
    print(f"➡️ Nombre de lignes : {len(df)}")
    print("📊 Valeurs manquantes (%) :")
    print((df.isna().mean() * 100).round(2))

    if keys:
        duplicates = df.duplicated(subset=keys).sum()
        print(f"🔎 Doublons sur {keys} : {duplicates}")

    # Colonnes numériques
    num_cols = df.select_dtypes(include=["number"]).columns
    if len(num_cols) > 0:
        print("\n📈 Statistiques numériques :")
        print(df[num_cols].describe().T)

    # Colonnes catégorielles
    cat_cols = df.select_dtypes(include=["object"]).columns
    if len(cat_cols) > 0:
        print("\n🔤 Colonnes catégorielles :")
        print(df[cat_cols].describe().T)

    # Colonnes datetime
    date_cols = df.select_dtypes(include=["datetime"]).columns
    if len(date_cols) > 0:
        print("\n📅 Colonnes temporelles :")
        print(df[date_cols].agg(["min", "max"]).T)


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)

    # Charger les tables
    pollution = pd.read_sql("SELECT * FROM pollution", conn, parse_dates=["time"])
    meteo = pd.read_sql("SELECT * FROM meteo", conn, parse_dates=["time"])
    trafic = pd.read_sql("SELECT * FROM trafic", conn)
    fusion = pd.read_sql("SELECT * FROM fusion", conn, parse_dates=["time"])

    print("✅ Connexion réussie à la base de données")

    # Vérifications
    check_missing_and_duplicates(pollution, "pollution", keys=["time", "station"])
    check_missing_and_duplicates(meteo, "meteo", keys=["time"])
    check_missing_and_duplicates(trafic, "trafic", keys=["Station", "year"])
    check_missing_and_duplicates(fusion, "fusion", keys=["time", "station"])

    conn.close()
