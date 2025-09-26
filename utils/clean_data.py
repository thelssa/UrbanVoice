import sqlite3
import pandas as pd

DB_PATH = "./db/urbanvoice.db"

def save_to_sql(conn, df, name):
    """Convertit toutes les colonnes datetime en string avant sauvegarde"""
    df = df.copy()

    # Conversion stricte des colonnes datetime -> string SQL-safe
    for col in df.columns:
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            df[col] = df[col].dt.strftime("%Y-%m-%d %H:%M:%S")

    df.to_sql(name, conn, if_exists="replace", index=False)
    print(f" Table sauvegardée : {name} ({len(df)} lignes)")


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)

    # Charger les tables brutes
    pollution = pd.read_sql("SELECT * FROM pollution", conn, parse_dates=["time"])
    meteo = pd.read_sql("SELECT * FROM meteo", conn, parse_dates=["time"])
    trafic = pd.read_sql("SELECT * FROM trafic", conn)

    print("🔹 Nettoyage pollution...")
    pollution_clean = pollution.drop_duplicates(subset=["time", "station"])
    print(f"  Doublons supprimés : {len(pollution) - len(pollution_clean)}")

    # Conversion des colonnes numériques
    for col in ["NO2", "PM10", "PM2.5"]:
        if col in pollution_clean.columns:
            pollution_clean[col] = pd.to_numeric(pollution_clean[col], errors="coerce")

    print("🔹 Nettoyage météo...")
    meteo_clean = meteo.drop_duplicates(subset=["time"])

    print("🔹 Nettoyage trafic...")
    trafic_clean = trafic[trafic["Trafic"] > 0]
    print(f"    Lignes supprimées (Trafic <=0): {len(trafic) - len(trafic_clean)}")

    print("🔹 Fusion pollution + météo...")
    fusion_clean = pollution_clean.merge(
        meteo_clean,
        on=["time", "year"],
        how="inner"
    )
    print(f"    Fusion finale : {fusion_clean.shape}")

    # Sauvegarde
    save_to_sql(conn, pollution_clean, "pollution_clean")
    save_to_sql(conn, meteo_clean, "meteo_clean")
    save_to_sql(conn, trafic_clean, "trafic_clean")
    save_to_sql(conn, fusion_clean, "fusion_clean")

    conn.close()
    print("🎉 Données nettoyées sauvegardées dans la base (tables *_clean).")
