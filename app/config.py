import os

def get_settings():
    return {
        "DATASET_PATH": os.getenv("DATASET_PATH", "/app/data/df_cleaned.csv"),
        "PIPELINE_PATH": os.getenv("PIPELINE_PATH", "/app/models/pipeline.cpkl"),
        "API_BASE_URL": (os.getenv("API_BASE_URL", "")).rstrip("/"),
        "JSON_SORT_KEYS": False,
    }





