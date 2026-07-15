from app.config.settings import settings

PROJECT_ID = settings.PROJECT_ID
DATASET = settings.BIGQUERY_DATASET
BUCKET_NAME = settings.BUCKET_NAME

WASTE_TABLE = f"{PROJECT_ID}.{DATASET}.waste_collection"