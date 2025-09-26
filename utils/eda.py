# eda.py
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

DB_PATH = "./db/urbanvoice.db"
FIG_DIR = "./figures"
os.makedirs(FIG_DIR, exist_ok=True)


# 1. Charger les tables nettoyées

conn = sqlite3.connect(DB_PATH)

pollution = pd.read_sql("SELECT * FROM pollution_clean", conn, parse_dates=["time"])
meteo = pd.read_sql("SELECT * FROM meteo_clean", conn, parse_dates=["time"])
trafic = pd.read_sql("SELECT * FROM trafic_clean", conn)
fusion = pd.read_sql("SELECT * FROM fusion_clean", conn, parse_dates=["time"])

conn.close()

print(" Données chargées :", {
    "pollution": pollution.shape,
    "meteo": meteo.shape,
    "trafic": trafic.shape,
    "fusion": fusion.shape
})


# 2. Tendances annuelles pollution

pollution_yearly = pollution.groupby(["year", "station"]).agg({
    "NO2": "mean",
    "PM10": "mean",
    "PM2.5": "mean"
}).reset_index()

plt.figure(figsize=(12, 6))
sns.lineplot(data=pollution_yearly, x="year", y="NO2", hue="station", marker="o")
plt.title("Évolution annuelle du NO₂ par station")
plt.ylabel("Concentration moyenne (µg/m³)")
plt.savefig(f"{FIG_DIR}/pollution_NO2_par_station.png")
plt.close()

plt.figure(figsize=(12, 6))
sns.lineplot(data=pollution_yearly, x="year", y="PM10", hue="station", marker="o")
plt.title("Évolution annuelle du PM10 par station")
plt.ylabel("Concentration moyenne (µg/m³)")
plt.savefig(f"{FIG_DIR}/pollution_PM10_par_station.png")
plt.close()


# 3. Impact du trafic sur la pollution

# Trafic annuel total par station
trafic_yearly = trafic.groupby(["year", "Station"]).agg({"Trafic": "sum"}).reset_index()

# Pollution moyenne annuelle toutes stations confondues
pollution_global = pollution.groupby("year").agg({
    "NO2": "mean",
    "PM10": "mean"
}).reset_index()

merged_trafic_pollution = trafic_yearly.groupby("year").agg({"Trafic": "sum"}).reset_index()
merged_trafic_pollution = merged_trafic_pollution.merge(pollution_global, on="year")

plt.figure(figsize=(8, 6))
sns.scatterplot(data=merged_trafic_pollution, x="Trafic", y="NO2", hue="year", palette="viridis", s=100)
sns.regplot(data=merged_trafic_pollution, x="Trafic", y="NO2", scatter=False, color="red")
plt.title("Lien entre trafic et NO₂ (annuel)")
plt.savefig(f"{FIG_DIR}/trafic_vs_NO2.png")
plt.close()


# 4. Impact de la météo

corr_matrix = fusion[["NO2", "PM10", "PM2.5", "temperature_2m", "relative_humidity_2m", "wind_speed_10m", "precipitation"]].corr()

plt.figure(figsize=(10, 6))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", center=0)
plt.title("Corrélations pollution - météo")
plt.savefig(f"{FIG_DIR}/corr_pollution_meteo.png")
plt.close()

#5. Corrélations entre polluants uniquement

polluants_corr = pollution[["NO2", "PM10", "PM2.5"]].corr()

plt.figure(figsize=(6, 5))
sns.heatmap(polluants_corr, annot=True, cmap="coolwarm", center=0)
plt.title("Corrélations entre polluants (NO₂, PM10, PM2.5)")
plt.savefig(f"{FIG_DIR}/corr_polluants.png")
plt.close()

# NO₂ vs température
plt.figure(figsize=(8, 6))
sns.scatterplot(data=fusion.sample(5000, random_state=42), x="temperature_2m", y="NO2", alpha=0.3)
sns.regplot(data=fusion, x="temperature_2m", y="NO2", scatter=False, color="red")
plt.title("Relation NO₂ - Température")
plt.savefig(f"{FIG_DIR}/NO2_vs_temperature.png")
plt.close()

# Exemple : PM10 vs vent
plt.figure(figsize=(8, 6))
sns.scatterplot(data=fusion.sample(5000, random_state=42), x="wind_speed_10m", y="PM10", alpha=0.3)
sns.regplot(data=fusion, x="wind_speed_10m", y="PM10", scatter=False, color="red")
plt.title("Relation PM10 - Vitesse du vent")
plt.savefig(f"{FIG_DIR}/PM10_vs_vent.png")
plt.close()

print(f"🎉 Analyses EDA terminées. Graphiques sauvegardés dans {FIG_DIR}/")
