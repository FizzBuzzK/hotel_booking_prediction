import os, joblib, logging
from flask import Flask
from .api import bp as api_bp
from .config import get_settings


log = logging.getLogger(__name__)


def create_app():
    app = Flask(__name__)

    # Settings
    settings = get_settings()
    app.config.update(settings)
    app.config.setdefault("JSON_SORT_KEYS", False)

    # Load model once
    pipeline_path = os.getenv("PIPELINE_PATH", "/app/models/pipeline.cpkl")
    app.config["PIPELINE"] = joblib.load(pipeline_path)
    log.info(f"Loaded pipeline from {pipeline_path}")

    # API
    app.register_blueprint(api_bp, url_prefix="/api")


    return app


