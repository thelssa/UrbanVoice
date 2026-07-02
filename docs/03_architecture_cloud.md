# Architecture Cloud – UrbanVoice

# 1. Présentation générale

UrbanVoice est un projet de Data Engineering dans le Cloud ayant pour objectif de collecter, stocker, transformer et analyser des données urbaines ouvertes afin d'étudier les interactions entre la pollution atmosphérique, les conditions météorologiques et le trafic.

L'architecture repose sur une approche **serverless** utilisant plusieurs services AWS afin de garantir une solution évolutive, sécurisée et facile à maintenir.

Le pipeline de données est organisé en plusieurs couches :

- ingestion des données ;
- stockage ;
- traitements ETL ;
- catalogue de métadonnées ;
- analyse ;
- visualisation.

---

# 2. Architecture Cloud

```text
                    +----------------------+
                    |  Sources Open Data   |
                    |----------------------|
                    | • Airparif           |
                    | • Open-Meteo         |
                    | • RATP Open Data     |
                    +----------+-----------+
                               |
                        Collecte des données
                               |
                     AWS Lambda / AWS Glue
                               |
                               ▼
                    +----------------------+
                    |      Amazon S3       |
                    |      Zone Raw        |
                    +----------+-----------+
                               |
                        Traitements ETL
                         AWS Glue Jobs
                               |
                               ▼
                    +----------------------+
                    |      Amazon S3       |
                    |   Zone Processed     |
                    +----------+-----------+
                               |
                    AWS Glue Data Catalog
                               |
                               ▼
                    +----------------------+
                    |    Amazon Athena     |
                    | Analyse SQL          |
                    +----------+-----------+
                               |
                 +-------------+--------------+
                 |                            |
                 ▼                            ▼
      Amazon SageMaker            Tableau de bord Streamlit
      Machine Learning              Visualisation des données
```

---

# 3. Flux de données

Le pipeline UrbanVoice suit les étapes suivantes :

| Étape | Description |
|-------|-------------|
| 1 | Collecte des jeux de données Open Data |
| 2 | Stockage des données brutes dans Amazon S3 (Raw) |
| 3 | Exécution des traitements ETL avec AWS Glue |
| 4 | Contrôle de la qualité des données |
| 5 | Stockage des données transformées dans la zone Processed |
| 6 | Enregistrement des métadonnées dans AWS Glue Data Catalog |
| 7 | Analyse des données avec Amazon Athena |
| 8 | Visualisation via Streamlit et exploitation par les modèles de Machine Learning |

---

# 4. Description des composants

## Amazon S3

Amazon S3 assure le stockage de l'ensemble des données du projet.

Deux zones de stockage sont définies :

- **Raw Zone** : stockage des données brutes téléchargées depuis les différentes sources.
- **Processed Zone** : stockage des données nettoyées et transformées.

Cette séparation garantit la traçabilité des traitements et facilite la reproductibilité des analyses.

---

## AWS Lambda

AWS Lambda automatise les traitements d'ingestion lorsque de nouvelles données sont disponibles.

Ses principaux avantages sont :

- architecture serverless ;
- montée en charge automatique ;
- réduction des coûts d'exploitation.

---

## AWS Glue

AWS Glue est responsable des traitements ETL.

Il permet notamment :

- le nettoyage des données ;
- l'harmonisation des schémas ;
- la transformation des données ;
- la génération des métadonnées.

---

## AWS Glue Data Catalog

Le Glue Data Catalog centralise l'ensemble des métadonnées du projet.

Il facilite :

- la découverte des jeux de données ;
- la documentation des schémas ;
- l'intégration avec Athena ;
- la gouvernance des données.

---

## Amazon Athena

Amazon Athena permet d'interroger directement les données stockées dans Amazon S3 à l'aide de requêtes SQL.

Ses avantages sont :

- aucune infrastructure à administrer ;
- facturation à la requête ;
- intégration native avec AWS Glue.

---

## Amazon SageMaker

Amazon SageMaker est utilisé pour entraîner et exécuter les modèles de Machine Learning destinés à prédire les niveaux de pollution et à réaliser des analyses environnementales.

---

## Streamlit

Streamlit permet de construire des tableaux de bord interactifs présentant :

- les niveaux de pollution ;
- les données météorologiques ;
- les indicateurs de trafic ;
- les résultats des modèles prédictifs.

---

# 5. Architecture de sécurité

La sécurité de l'infrastructure repose sur plusieurs services AWS.

| Service AWS | Rôle |
|-------------|------|
| AWS IAM | Gestion des identités et des autorisations |
| AWS KMS | Chiffrement des données |
| Amazon CloudWatch | Supervision des ressources et centralisation des journaux |
| Amazon SNS | Envoi d'alertes en cas d'incident |
| Amazon S3 Versioning | Historique des fichiers et restauration des versions précédentes |

L'ensemble de ces services contribue à protéger les données et à garantir leur disponibilité.

---

# 6. Mécanismes de gouvernance

Des mécanismes de gouvernance sont appliqués à chaque étape du pipeline.

| Étape | Contrôle appliqué |
|--------|-------------------|
| Collecte | Vérification des sources de données |
| Ingestion | Validation du format des fichiers |
| Stockage | Séparation Raw / Processed et S3 Versioning |
| Traitement | Contrôles qualité et validation des transformations ETL |
| Métadonnées | Documentation via AWS Glue Data Catalog |
| Analyse | Accès en lecture seule avec Amazon Athena |
| Visualisation | Accès réservé aux utilisateurs autorisés |

---

# 7. Traçabilité des données (Data Lineage)

Le parcours complet des données est le suivant :

```text
Airparif
          \
           \
Open-Meteo ----> Zone Raw (Amazon S3)
                 │
                 ▼
          Nettoyage des données
                 │
                 ▼
      Zone Processed (Amazon S3)
                 │
                 ▼
     AWS Glue Data Catalog
                 │
                 ▼
        Amazon Athena
                 │
        +--------+--------+
        |                 |
        ▼                 ▼
 Machine Learning     Dashboard Streamlit
```

Chaque transformation est documentée afin de garantir la traçabilité complète des données, depuis leur collecte jusqu'à leur exploitation.

---

# 8. Évolutivité de l'architecture

L'architecture proposée est entièrement évolutive.

L'ajout de nouvelles sources de données ou l'augmentation du volume des données ne nécessite aucune modification majeure de l'infrastructure grâce aux services serverless AWS.

Les principaux avantages sont :

- montée en charge automatique ;
- haute disponibilité ;
- tolérance aux pannes ;
- optimisation des coûts.

---

# 9. Supervision et surveillance

Le suivi du bon fonctionnement de l'architecture est assuré par Amazon CloudWatch.

Les principaux indicateurs surveillés sont :

- état des traitements ETL ;
- durée d'exécution des jobs Glue ;
- exécution des fonctions Lambda ;
- erreurs des traitements ;
- consommation du stockage Amazon S3 ;
- temps d'exécution des requêtes Athena.

En cas d'anomalie, une notification est automatiquement envoyée via Amazon SNS afin de permettre une intervention rapide.

---

# 10. Conclusion

L'architecture Cloud d'UrbanVoice combine les services serverless d'AWS avec les principes de gouvernance des données afin de construire une plateforme fiable, sécurisée et évolutive.

La séparation des données brutes et transformées, l'utilisation d'un catalogue de métadonnées, les mécanismes de contrôle qualité ainsi que les dispositifs de sécurité garantissent une gestion cohérente des données tout au long de leur cycle de vie.

Cette architecture répond aux besoins du projet tout en facilitant son évolution future vers des volumes de données plus importants ou l'intégration de nouvelles sources Open Data.