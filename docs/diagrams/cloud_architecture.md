                        UrbanVoice Cloud Architecture

 ┌─────────────────────────────────────────────────────────────┐
 │                     Open Data Sources                       │
 │                                                             │
 │   Airparif        Open-Meteo        RATP Open Data          │
 └───────────────┬───────────────┬─────────────────────────────┘
                 │
                 ▼
          AWS Lambda (Ingestion)
                 │
                 ▼
         Amazon S3 - Raw Zone
                 │
                 ▼
         AWS Glue ETL Jobs
                 │
        ┌────────┴────────┐
        │                 │
        ▼                 ▼
 AWS Glue Data      Data Quality
     Catalog     (Great Expectations)
        │                 │
        └────────┬────────┘
                 ▼
      Amazon S3 - Processed Zone
                 │
                 ▼
           Amazon Athena
                 │
        ┌────────┴─────────┐
        ▼                  ▼
 Amazon SageMaker     Streamlit Dashboard

──────────────────────────────────────────────

IAM
KMS
CloudWatch
SNS
S3 Versioning