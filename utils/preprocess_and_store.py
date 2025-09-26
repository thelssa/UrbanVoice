import pandas as pd
import sqlite3
import os

DB_PATH = "./db/urbanvoice.db"


# 1. Prétraitement Pollution multi-stations

def preprocess_pollution_multi():
    pollution_files = [
        "./data/pollution_raw_Chatelet.csv",
        "./data/pollution_raw_Auber.csv",
        "./data/pollution_raw_Franklin_D._Roosevelt.csv"
    ]
    dfs = []
    for path in pollution_files:
        df = pd.read_csv(path, low_memory=False)
        print(f"[DEBUG Pollution] Colonnes dans {path} : {df.columns.tolist()}")

        # Harmoniser le nom de la colonne temps
        time_col = "DATE/HEURE" if "DATE/HEURE" in df.columns else "date/heure"
        df = df.rename(columns={time_col: "time"})

        # Colonnes utiles
        keep = ["time", "NO2", "PM10", "PM2.5", "station"] if "PM2.5" in df.columns else ["time", "NO2", "PM10", "station"]
        df = df[keep]

        # Nettoyage : remplacer ND/None par NaN puis conversion en float
        for col in ["NO2", "PM10", "PM2.5"]:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

        # Conversion du temps
        df["time"] = pd.to_datetime(df["time"], errors="coerce", utc=True)
        df["year"] = df["time"].dt.year

        print(f" {path.split('_')[-1].replace('.csv','')} -> {len(df)} lignes")
        dfs.append(df)

    df_all = pd.concat(dfs, ignore_index=True)
    print(f" Pollution multi-stations finale : {df_all.shape}")
    print(" Colonnes pollution :", df_all.columns.tolist())
    return df_all



# 2. Prétraitement Météo

def preprocess_meteo():
    dfs = []
    for year in range(2013, 2021):
        path = f"./data/meteo_raw_{year}.csv"
        df = pd.read_csv(path, low_memory=False)
        print(f"[DEBUG Meteo] Colonnes dans {path} : {df.columns.tolist()}")
        df["time"] = pd.to_datetime(df["time"], errors="coerce")
        df["year"] = df["time"].dt.year
        dfs.append(df)
    df_all = pd.concat(dfs, ignore_index=True)
    print(f" Météo : {df_all.shape}")
    return df_all



# 3. Prétraitement Trafic

def preprocess_trafic():
    dfs = []
    for year in range(2014, 2021):
        path = f"./data/trafic_raw_{year}.csv"
        df = pd.read_csv(path, sep=";", low_memory=False)
        print(f"[DEBUG Trafic] Colonnes dans {path} : {df.columns.tolist()}")

        # Renommer colonnes
        df = df.rename(columns={"Réseau": "Reseau", "Trafic": "Trafic", "Station": "Station", "Ville": "Ville"})
        df["year"] = year

        # Nettoyage Trafic : forcer numérique
        df["Trafic"] = pd.to_numeric(df["Trafic"], errors="coerce")

        dfs.append(df[["Reseau", "Station", "Trafic", "Ville", "year"]])
    df_all = pd.concat(dfs, ignore_index=True)
    print(f" Trafic : {df_all.shape}")
    return df_all



# 4. Fusion Pollution + Météo

def make_fusion(pollution, meteo):
    # Normaliser time (sans UTC pour éviter erreurs merge)
    pollution["time"] = pd.to_datetime(pollution["time"]).dt.tz_localize(None)
    meteo["time"] = pd.to_datetime(meteo["time"]).dt.tz_localize(None)

    fusion = pollution.merge(
        meteo,
        on=["time", "year"],
        how="inner"
    )
    print(f" Fusion pollution + météo : {fusion.shape}")
    return fusion



# 5. Exécution principale

if __name__ == "__main__":
    os.makedirs("./db", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)

    pollution = preprocess_pollution_multi()
    meteo = preprocess_meteo()
    trafic = preprocess_trafic()
    fusion = make_fusion(pollution, meteo)

    # Sauvegarde en base
    pollution.to_sql("pollution", conn, if_exists="replace", index=False)
    meteo.to_sql("meteo", conn, if_exists="replace", index=False)
    trafic.to_sql("trafic", conn, if_exists="replace", index=False)
    fusion.to_sql("fusion", conn, if_exists="replace", index=False)

    conn.commit()
    conn.close()
    print("🎉 Données nettoyées et stockées dans ./db/urbanvoice.db")
