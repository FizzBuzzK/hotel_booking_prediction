import os
from pathlib import Path
from dotenv import load_dotenv

from app import create_app
from app.dashapp import init_dash


# Load local overrides (not used in Cloud Run)
load_dotenv(".env.local")

# Local defaults if not provided
os.environ.setdefault("DATASET_PATH", str(Path(__file__).resolve().parent / "data" / "df_cleaned.csv"))
os.environ.setdefault("PIPELINE_PATH", str(Path(__file__).resolve().parent / "models" / "pipeline.cpkl"))


server = create_app()
dash_app = init_dash(server)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8080))
    server.run(host="0.0.0.0", port=port, debug=True, threaded=True, use_reloader=False)


