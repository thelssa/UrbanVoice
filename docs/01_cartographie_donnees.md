# Cartographie des Données – UrbanVoice

# 1. Introduction

UrbanVoice est un projet de Data Engineering dans le Cloud ayant pour objectif d'étudier les interactions entre la pollution atmosphérique, les conditions météorologiques et le trafic urbain à partir de jeux de données Open Data.

Le projet intègre plusieurs sources de données publiques qui sont collectées, stockées, transformées puis analysées à travers un pipeline ETL déployé sur AWS.

Cette cartographie présente les différents jeux de données manipulés, leur provenance, leur cycle de vie, leur classification ainsi que les principales transformations appliquées.


# 2. Cartographie des données

| Jeu de données | Source | Format | Fréquence | Responsable | Zone Cloud | Classification |
|---------------|--------|--------|-----------|-------------|------------|----------------|
| Données de pollution | Airparif | CSV | Selon la fréquence de publication | Data Owner | Amazon S3 Raw / Processed | Publique |
| Données météorologiques | Open-Meteo | CSV | Historique / périodique | Data Steward | Amazon S3 Raw / Processed | Publique |
| Données de trafic | RATP Open Data | CSV | Selon la fréquence de publication | Data Steward | Amazon S3 Raw / Processed | Publique |
| Jeu de données consolidé | Pipeline ETL UrbanVoice | CSV / Parquet | Après chaque traitement ETL | Data Custodian | Amazon S3 Processed | Interne au projet |

# 3. Inventaire des données

## Jeu de données de pollution

### Principaux attributs

- Station
- Date
- NO₂
- PM10
- PM2.5
- O₃

### Utilisation

- Analyse de la qualité de l'air
- Prédiction des niveaux de pollution
- Visualisation dans les tableaux de bord

## Jeu de données météorologiques

### Principaux attributs

- Date
- Température
- Humidité
- Vitesse du vent
- Précipitations

### Utilisation

- Analyse environnementale
- Enrichissement des modèles de Machine Learning

## Jeu de données de trafic

### Principaux attributs

- Date
- Station
- Nombre de voyageurs

### Utilisation

- Analyse de la mobilité urbaine
- Corrélation avec les indicateurs de pollution

# 4. Flux des données

Le pipeline de données suit les étapes suivantes :

```text
Sources Open Data
        │
        ▼
Collecte des données
        │
        ▼
Amazon S3 (Zone Raw)
        │
        ▼
Traitements ETL (AWS Glue)
        │
        ▼
Contrôles qualité
        │
        ▼
Amazon S3 (Zone Processed)
        │
        ▼
AWS Glue Data Catalog
        │
        ▼
Amazon Athena
        │
   +----+----+
   |         |
   ▼         ▼
Dashboard   Machine Learning
Streamlit   SageMaker
```

Chaque étape du pipeline garantit la traçabilité des données et permet de conserver une distinction entre les données brutes et les données transformées.


# 5. Transformations appliquées

Les principales transformations réalisées au cours du pipeline ETL sont les suivantes :

- suppression des doublons ;
- gestion des valeurs manquantes ;
- harmonisation des formats de date ;
- standardisation des schémas ;
- fusion des différents jeux de données ;
- création de nouvelles variables pour le Machine Learning.

Ces traitements permettent d'obtenir un jeu de données homogène et exploitable.

# 6. Cycle de vie des données

Les données suivent le cycle de vie ci-dessous.

| Étape | Description |
|--------|-------------|
| Collecte | Téléchargement des jeux de données Open Data |
| Stockage | Conservation des données brutes dans Amazon S3 (Raw) |
| Traitement | Nettoyage, normalisation et fusion des données |
| Validation | Contrôle qualité avant exploitation |
| Stockage Processed | Sauvegarde des données transformées |
| Exploitation | Analyse avec Athena, tableaux de bord et Machine Learning |
| Archivage | Conservation des données historiques |


# 7. Classification des données

Les données manipulées dans UrbanVoice sont classées selon leur niveau de sensibilité.

| Type de données | Classification | Justification |
|-----------------|---------------|---------------|
| Données de pollution | Publique | Données Open Data |
| Données météorologiques | Publique | Données Open Data |
| Données de trafic | Publique | Données Open Data |
| Jeux de données transformés | Interne au projet | Résultat des traitements ETL |
| Métadonnées | Interne au projet | Documentation technique |

# 8. Métadonnées

Chaque jeu de données est documenté à l'aide des informations suivantes :

- nom du jeu de données ;
- source ;
- date de collecte ;
- fréquence de mise à jour ;
- format du fichier ;
- nombre d'enregistrements ;
- description des variables ;
- responsable des données (Data Owner).

Cette documentation facilite la recherche, la compréhension et la traçabilité des données.

# 9. Traçabilité des données

Afin de garantir la reproductibilité des traitements, chaque jeu de données est associé à :

- sa source d'origine ;
- sa date de collecte ;
- son historique des transformations ;
- son emplacement dans Amazon S3 ;
- les traitements ETL appliqués ;
- les métadonnées enregistrées dans AWS Glue Data Catalog.

Cette traçabilité permet de suivre le parcours complet d'une donnée depuis sa collecte jusqu'à son exploitation dans les tableaux de bord ou les modèles de Machine Learning.

# 10. Conclusion

La cartographie des données d'UrbanVoice offre une vision globale des jeux de données utilisés, de leur origine, de leurs transformations et de leur cycle de vie.

Associée aux mécanismes de gouvernance mis en place, elle garantit une gestion cohérente, traçable et sécurisée des données tout au long du projet. Cette approche facilite également l'évolution future de la plateforme et l'intégration de nouvelles sources Open Data.