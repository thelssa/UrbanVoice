import requests
import pandas as pd
import os

DATA_DIR = "./data"
os.makedirs(DATA_DIR, exist_ok=True)


# 1. Pollution (fichiers locaux par station)

def load_pollution(files: dict):
    """
    files = {
        "Chatelet": "./data/pollution_chatelet_2013_2020.csv",
        "Franklin D. Roosevelt": "./data/pollution_franklin_2013_2020.csv",
        "Auber": "./data/pollution_auber_2013_2020.csv",
    }
    """
    all_stations = []
    for station, filepath in files.items():
        try:
            df = pd.read_csv(filepath, sep=";")
            df["station"] = station
            df.to_csv(f"{DATA_DIR}/pollution_raw_{station.replace(' ', '_')}.csv", index=False)
            print(f"[Pollution] {station} -> {len(df)} lignes sauvegardées")
            all_stations.append(df)
        except Exception as e:
            print(f"⚠️ Pollution {station} indisponible : {e}")

    if all_stations:
        df_all = pd.concat(all_stations, ignore_index=True)
        df_all.to_csv(f"{DATA_DIR}/pollution_raw_all.csv", index=False)
        print(f"[Pollution] Fusion -> {len(df_all)} lignes")
        return df_all
    return pd.DataFrame()



# 2. Météo (Open-Meteo Archive)

def load_meteo(year: int):
    url = (
        f"https://archive-api.open-meteo.com/v1/archive?"
        f"latitude=48.8566&longitude=2.3522&hourly=temperature_2m,"
        f"relative_humidity_2m,wind_speed_10m,precipitation&"
        f"start_date={year}-01-01&end_date={year}-12-31&timezone=Europe/Paris"
    )
    r = requests.get(url)
    r.raise_for_status()
    df = pd.DataFrame(r.json()["hourly"])
    outfile = f"{DATA_DIR}/meteo_raw_{year}.csv"
    df.to_csv(outfile, index=False)
    print(f"[Météo] {year} -> {len(df)} lignes sauvegardées")
    return df



# 3. Trafic (RATP / IDFM)

def load_trafic(year: int):
    url = (
        f"https://data.ratp.fr/explore/dataset/trafic-annuel-entrant-par-station-du-reseau-ferre-{year}/download"
        f"?format=csv&timezone=Europe/Paris&use_labels_for_header=true"
    )
    try:
        r = requests.get(url)
        r.raise_for_status()
        outfile = f"{DATA_DIR}/trafic_raw_{year}.csv"
        with open(outfile, "wb") as f:
            f.write(r.content)
        df = pd.read_csv(outfile, sep=";")
        print(f"[Trafic] {year} -> {len(df)} lignes sauvegardées")
        return df
    except Exception as e:
        print(f"⚠️ Trafic {year} indisponible : {e}")
        return pd.DataFrame()



# 4. Main
if __name__ == "__main__":
    pollution_files = {
        "Chatelet": "./data/pollution_chatelet_2013_2020.csv",
        "Franklin D. Roosevelt": "./data/pollution_franklin_2013_2020.csv",
        "Auber": "./data/pollution_auber_2013_2020.csv",
    }
    load_pollution(pollution_files)

    # Météo et Trafic
    for year in range(2013, 2021):
        load_meteo(year)
        load_trafic(year)