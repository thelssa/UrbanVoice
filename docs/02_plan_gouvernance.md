# Plan de Gouvernance des Données – UrbanVoice

# 1. Introduction

## 1.1 Contexte

UrbanVoice est un projet de Data Engineering dans le Cloud visant à analyser les relations entre la pollution atmosphérique, les conditions météorologiques et le trafic urbain à partir de jeux de données Open Data.

Le projet intègre plusieurs sources de données hétérogènes à travers un pipeline ETL permettant de collecter, stocker, transformer et analyser les données avant leur exploitation dans des tableaux de bord interactifs et des modèles de Machine Learning.

Bien que les données utilisées soient publiques, la mise en place d'une gouvernance des données est essentielle afin de garantir leur qualité, leur traçabilité, leur sécurité et leur cohérence tout au long de leur cycle de vie.


## 1.2 Objectifs

Ce plan de gouvernance poursuit les objectifs suivants :

- Garantir la qualité, la fiabilité et la cohérence des données.
- Définir clairement les rôles et responsabilités des différents acteurs.
- Assurer la traçabilité des traitements réalisés.
- Sécuriser les ressources cloud et les données stockées.
- Standardiser les pratiques de gestion des données.
- Faciliter la maintenance, l'évolution et la réutilisation du projet.


## 1.3 Champ d'application

Ce plan de gouvernance couvre l'ensemble des données manipulées dans le projet UrbanVoice :

- Données de pollution (Airparif)
- Données météorologiques (Open-Meteo)
- Données de trafic (RATP Open Data)
- Jeux de données transformés produits par le pipeline ETL
- Métadonnées associées aux différents jeux de données

# 2. Vision de la Gouvernance

Dans UrbanVoice, les données sont considérées comme un actif stratégique.

La gouvernance mise en place vise à garantir que chaque jeu de données soit :

- fiable ;
- complet ;
- cohérent ;
- documenté ;
- traçable ;
- sécurisé ;
- réutilisable.

Cette démarche permet d'améliorer la confiance dans les résultats analytiques, de faciliter la collaboration entre les membres du projet et d'assurer une exploitation responsable des données.


# 3. Rôles et Responsabilités

La gouvernance repose sur une répartition claire des responsabilités.

| Rôle | Responsabilités |
|------|-----------------|
| **Data Owner** | Définit les règles métier, valide les jeux de données et les indicateurs utilisés. |
| **Data Steward** | Assure la qualité des données, maintient la documentation et les métadonnées. |
| **Data Custodian** | Gère l'infrastructure cloud, le stockage, les sauvegardes et la sécurité. |
| **Data User** | Utilise les données conformément aux politiques de gouvernance. |

## Matrice des responsabilités

| Activité | Data Owner | Data Steward | Data Custodian | Data User |
|----------|:----------:|:------------:|:--------------:|:---------:|
| Collecte des données | ✓ | | | |
| Validation métier | ✓ | | | |
| Contrôle qualité | | ✓ | | |
| Documentation | | ✓ | | |
| Gestion des métadonnées | | ✓ | | |
| Stockage cloud | | | ✓ | |
| Sécurité cloud | | | ✓ | |
| Utilisation des données | | | | ✓ |

# 4. Processus de Gouvernance des Données

## 4.1 Collecte des données

Les données sont collectées exclusivement auprès de fournisseurs Open Data reconnus :

- Airparif
- Open-Meteo
- RATP Open Data

Les jeux de données sont téléchargés au format CSV avant leur intégration dans le pipeline ETL.


## 4.2 Gestion de la qualité des données

Avant toute exploitation, plusieurs contrôles sont réalisés :

- détection des valeurs manquantes ;
- suppression des doublons ;
- validation du schéma ;
- vérification des types de données ;
- contrôle du format des dates ;
- détection des valeurs aberrantes ;
- contrôle de cohérence entre les différentes sources.

Les données ne satisfaisant pas aux critères de qualité définis ne sont pas transférées vers la zone **Processed** et doivent être corrigées avant toute exploitation.

## 4.3 Sécurité des données

Même si les données sont publiques, l'infrastructure cloud doit être protégée.

Les principales mesures mises en œuvre sont :

- gestion des accès avec AWS IAM ;
- chiffrement des données grâce à AWS KMS ;
- contrôle des accès basé sur les rôles (RBAC) ;
- sauvegarde automatique des données ;
- surveillance de l'infrastructure avec Amazon CloudWatch ;
- gestion des versions des fichiers grâce à Amazon S3 Versioning.

## 4.4 Cycle de vie des données

Les données suivent le cycle de vie suivant :

1. Collecte
2. Stockage dans la zone **Raw**
3. Nettoyage
4. Transformation
5. Validation
6. Stockage dans la zone **Processed**
7. Analyse
8. Visualisation
9. Archivage


## 4.5 Partage des données

Les données transformées sont accessibles uniquement via les services autorisés du projet :

- Tableau de bord Streamlit
- Notebooks analytiques
- Modèles de Machine Learning

Les données brutes restent inchangées afin de garantir la reproductibilité des traitements.

# 5. Normes et Politiques

## 5.1 Politique de nommage

Les fichiers suivent une convention de nommage standardisée.

**Exemples :**

```
pollution_raw_2019.csv
meteo_raw_2020.csv
trafic_raw_2021.csv
```

## 5.2 Politique de stockage

Les données sont organisées en deux zones :

- **Raw Zone** : données brutes conservées sans modification.
- **Processed Zone** : données nettoyées, validées et prêtes à être exploitées.

Cette séparation garantit la traçabilité des traitements et facilite la reprise des pipelines.

## 5.3 Formats des données

Les données sont actuellement stockées au format :

- CSV

Une évolution vers le format **Parquet** est prévue afin d'améliorer les performances analytiques et de réduire les coûts de stockage.

## 5.4 Métadonnées

Chaque jeu de données est documenté avec les informations suivantes :

- source ;
- date de collecte ;
- fréquence de mise à jour ;
- propriétaire des données (Data Owner) ;
- format ;
- description des variables.

## 5.5 Documentation

L'ensemble de la documentation liée à la gouvernance est centralisé dans le dossier `docs/`.


# 6. Gouvernance Cloud

La gouvernance des données s'appuie sur plusieurs services AWS.

| Service AWS | Rôle dans la gouvernance |
|-------------|--------------------------|
| Amazon S3 | Stockage des données Raw et Processed |
| AWS Glue | ETL et catalogue de métadonnées |
| AWS Glue Data Catalog | Documentation des jeux de données |
| AWS IAM | Gestion des identités et des accès |
| AWS KMS | Chiffrement des données |
| Amazon CloudWatch | Supervision et journalisation |
| AWS Lambda | Automatisation des traitements |
| Amazon SNS | Notifications en cas d'échec des traitements |


# 7. Indicateurs de Qualité

Les indicateurs suivants permettent de suivre la qualité des données.

| Indicateur | Objectif |
|------------|----------|
| Valeurs manquantes | < 2 % |
| Doublons | < 1 % |
| Taux de complétude | > 98 % |
| Succès des traitements ETL | > 99 % |
| Actualisation des données | Conforme à la fréquence des sources |
| Disponibilité du tableau de bord | > 99 % |


# 8. Gestion des Risques

| Risque | Impact | Mesure d'atténuation |
|--------|--------|----------------------|
| Valeurs manquantes | Dégradation de la qualité des analyses | Validation automatique |
| Doublons | Résultats faussés | Nettoyage des données |
| Évolution du schéma des données | Échec des traitements ETL | AWS Glue Data Catalog |
| Accès non autorisé | Risque de sécurité | Politiques AWS IAM |
| Perte de données | Perte d'informations | Sauvegardes et S3 Versioning |


# 9. Amélioration Continue

La gouvernance évoluera progressivement avec le projet.

Les principales améliorations prévues sont :

- automatisation des contrôles qualité avec Great Expectations ;
- enrichissement des métadonnées ;
- mise en place d'un catalogue de données complet ;
- visualisation du Data Lineage ;
- amélioration du monitoring de la gouvernance ;
- revue régulière des politiques de gouvernance.


# 10. Conclusion

La mise en place d'un plan de gouvernance des données permet de structurer le projet UrbanVoice autour de bonnes pratiques de qualité, de sécurité et de traçabilité.

Grâce à la définition de rôles clairement identifiés, à la mise en œuvre de politiques de gestion des données et à l'utilisation des services AWS adaptés, le projet garantit la fiabilité des données exploitées tout en facilitant son évolution future.

Bien que les jeux de données soient publics, cette démarche de gouvernance assure une exploitation responsable des données et constitue un socle solide pour un projet de Data Engineering déployé dans le Cloud.