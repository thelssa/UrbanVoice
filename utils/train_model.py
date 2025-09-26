import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline


# 1. Paramètres

DB_PATH = "./db/urbanvoice.db"
FIG_DIR = "./figures"


# 2. Charger les données

conn = sqlite3.connect(DB_PATH)
fusion = pd.read_sql("SELECT * FROM fusion_clean", conn)
conn.close()

print(f"✅ Jeu de données ML : {fusion.shape}")

# Features (X) et cibles (y)
features = ["temperature_2m", "relative_humidity_2m", "wind_speed_10m", "precipitation", "Trafic"]
targets = ["NO2", "PM10"]  # PM2.5 ignoré (trop de NaN)

# Joindre trafic annuel par station
conn = sqlite3.connect(DB_PATH)
trafic = pd.read_sql("SELECT * FROM trafic_clean", conn)
conn.close()

fusion["year"] = fusion["year"].astype(int)
trafic["year"] = trafic["year"].astype(int)

fusion = fusion.merge(trafic.groupby("year")["Trafic"].mean().reset_index(), on="year", how="left")

# Agrégation annuelle (station moyenne)
data = fusion.groupby("year")[features + targets].mean().reset_index()

print(f"✅ Données agrégées pour ML : {data.shape}")


# 3. Modèles

models = {
    "RandomForest": RandomForestRegressor(n_estimators=200, random_state=42),
    "GradientBoosting": GradientBoostingRegressor(n_estimators=200, random_state=42)
}


# 4. Entraînement

results = {}

for target in targets:
    df = data.dropna(subset=[target])
    X = df[features]
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    results[target] = {}

    for name, model in models.items():
        # Pipeline avec imputation
        pipe = Pipeline([
            ("imputer", SimpleImputer(strategy="mean")),
            ("model", model)
        ])

        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)

        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)

        results[target][name] = {"rmse": rmse, "r2": r2}

        print(f"\n🔹 {name} - {target}")
        print(f"   RMSE = {rmse:.2f}")
        print(f"   R² = {r2:.2f}")

        # Importance des variables
        importances = pipe.named_steps["model"].feature_importances_
        fi_df = pd.DataFrame({"feature": features, "importance": importances}).sort_values("importance", ascending=False)

        plt.figure(figsize=(6, 4))
        sns.barplot(x="importance", y="feature", data=fi_df, palette="viridis", legend=False)
        plt.title(f"Importance des variables pour {target} ({name})")
        plt.tight_layout()
        plt.savefig(f"{FIG_DIR}/feature_importance_{target}_{name}.png")
        plt.close()

        # Prédit vs réel
        plt.figure(figsize=(5, 5))
        plt.scatter(y_test, y_pred, alpha=0.6)
        plt.plot([y.min(), y.max()], [y.min(), y.max()], "--r")
        plt.xlabel("Réel")
        plt.ylabel("Prédit")
        plt.title(f"{target} - Prédit vs Réel ({name})")
        plt.tight_layout()
        plt.savefig(f"{FIG_DIR}/pred_vs_real_{target}_{name}.png")
        plt.close()


# 5. Résultats finaux

print("\n📊 Résultats finaux :")
for target, res in results.items():
    print(f"\n--- {target} ---")
    for model, metrics in res.items():
        print(f"{model}: RMSE={metrics['rmse']:.2f}, R²={metrics['r2']:.2f}")
