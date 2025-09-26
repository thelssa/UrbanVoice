# 🌍 UrbanVoice — Hackathon EFREI 2025

UrbanVoice est un projet académique réalisé dans le cadre du **Hackathon EFREI 2025**.  
Il vise à analyser la relation entre **mobilité urbaine, météo et qualité de l’air à Paris** afin de mieux comprendre leurs interactions et proposer des pistes pour une **ville durable et intelligente**.

---

## 📌 Contexte
Les villes modernes génèrent une quantité massive de données provenant :
- des capteurs urbains,
- des réseaux de transport,
- des conditions météorologiques,
- et des mesures de pollution.

Exploiter ces données permet de concevoir des solutions pour :
- améliorer la qualité de vie,
- réduire la pollution,
- optimiser la mobilité urbaine.

---

## ❓ Problématique
**Comment la météo et la fréquentation des transports influencent-ils la qualité de l’air à Paris, et quelles pistes d’amélioration peut-on proposer pour rendre la ville plus durable et intelligente ?**

---

## 🎯 Objectifs
- Intégrer et analyser trois sources de données ouvertes (**pollution**, **météo**, **trafic**).  
- Étudier les **corrélations** entre mobilité, météo et pollution atmosphérique.  
- Construire un **modèle prédictif léger** pour estimer la pollution en fonction des conditions.  
- Développer un **dashboard interactif** pour visualiser les résultats et tester des scénarios.  

---

## 📊 Données utilisées

### 1. Pollution atmosphérique
- Source : [Airparif / data.gouv.fr](https://data.iledefrance-mobilites.fr/)  
- Période : **2013 – 2020**  
- Variables : NO₂, PM10, PM2.5, O₃  

### 2. Météo (Open-Meteo Archive)
- Source : [Open-Meteo API](https://open-meteo.com/)  
- Période : **2013 – 2020**  
- Variables : température, humidité relative, vitesse du vent, précipitations  
- Fréquence : **horaire**

### 3. Trafic RATP
- Source : [RATP Open Data](https://data.ratp.fr/)  
- Période : **2013 – 2020**  
- Variables : fréquentation, lignes de métro/RER, arrêts  

---

## 🏗️ Structure du projet

```

urbanvoice/
│── app/                   # Application Streamlit
│   └── app.py
│
│── config/                # Fichiers de configuration
│
│── data/
│   ├── raw/               # Données brutes (pollution, météo, trafic)
│   ├── processed/         # Données nettoyées et agrégées
│
│── db/
│   └── urbanvoice.db      # Base SQLite
│
│── figures/               # Graphiques EDA
│
│── utils/                 # Scripts du pipeline
│   ├── ingestion.py        # Collecte & intégration des données
│   ├── clean_data.py       # Nettoyage et transformation
│   ├── preprocess_and_store.py # Enregistrement en base
│   ├── eda.py              # Analyses exploratoires
│   ├── train_model.py      # Modèle prédictif
│   ├── check_quality.py    # Contrôle qualité
│   └── check_database.py   # Vérification DB
│
│── requirements.txt        # Dépendances Python

````

---

## ⚙️ Installation

### 1. Cloner le repo
```bash
git clone https://github.com/<ton_compte>/urbanvoice.git
cd urbanvoice
````

### 2. Créer un environnement virtuel

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # Linux/Mac
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## 📥 Pipeline de traitement

### Étape 1 : Ingestion des données

```bash
python utils/ingestion.py
```

👉 Télécharge et stocke les données brutes dans `data/raw/`

### Étape 2 : Nettoyage et intégration

```bash
python utils/clean_data.py
```

👉 Normalisation, gestion des valeurs manquantes, harmonisation temporelle

### Étape 3 : Stockage en base

```bash
python utils/preprocess_and_store.py
```

👉 Sauvegarde dans `db/urbanvoice.db`

---

## 📊 Analyses exploratoires (EDA)

Visualisation des tendances :

* Pollution par saison / météo.
* Corrélations trafic ↔ pollution.
* Évolution temporelle 2013–2020.

```bash
python utils/eda.py
```

👉 Graphiques sauvegardés dans `figures/`

---

## 🤖 Modélisation

Construction d’un modèle prédictif léger (régression) pour estimer la pollution en fonction du trafic et des conditions météo.

```bash
python utils/train_model.py
```

---

## 📺 Dashboard

Un **dashboard Streamlit** pour explorer :

* Les données intégrées.
* Les corrélations.
* Les prédictions du modèle.

```bash
streamlit run app/app.py
```

---

## 🚀 Roadmap

* [x] Collecte pollution, météo, trafic
* [ ] Nettoyage et intégration en base
* [ ] EDA : tendances et corrélations
* [ ] Modèle prédictif pollution
* [ ] Dashboard final

---

## 👥 Équipe

Projet développé dans le cadre du **Hackathon EFREI 2025**

* **Thelma LUM**
* **Mai PHUONG**

