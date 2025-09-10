from flask import current_app, request, jsonify
from werkzeug.exceptions import BadRequest
import pandas as pd
from . import bp

import os, json



NUMERIC_COLS = [
    "lead_time", "stays_in_weekend_nights", "stays_in_week_nights", "adults",
    "children", "babies", "previous_cancellations", "previous_bookings_not_canceled",
    "booking_changes", "days_in_waiting_list", "required_car_parking_spaces",
    "total_of_special_requests",
]
CATEGORICAL_COLS = [
    "hotel", "arrival_date_month", "meal", "country", "market_segment",
    "distribution_channel", "is_repeated_guest", "reserved_room_type",
    "assigned_room_type", "deposit_type", "customer_type",
]
REQUIRED = NUMERIC_COLS + CATEGORICAL_COLS



# ========== Health check API ==========
@bp.get("/health")
def health():
    return {"status": "ok"}, 200



# ========== Convert Data ==========
def _to_dataframe(payload: dict) -> pd.DataFrame:

    # 1) Coerce numeric safely
    row = {}
    for f in NUMERIC_COLS:

        v = payload.get(f, None)

        if v in ("", None):
            raise BadRequest(f"Field '{f}' must be numeric and non-empty.")
        
        try:
            row[f] = float(v)

        except Exception:
            raise BadRequest(f"Field '{f}' must be numeric. Got: {v!r}")

    # 2) Keep categoricals as strings
    for f in CATEGORICAL_COLS:
        row[f] = "" if payload.get(f) is None else str(payload.get(f))

    return pd.DataFrame([row], columns=REQUIRED)



# ========== Predict API ==========
@bp.post("/predict")
def predict():
    payload = request.get_json(silent=True) or {}
    try:
        df = _to_dataframe(payload)
        
    except BadRequest as e:
        return jsonify({"error": str(e)}), 400

    pipe = current_app.config["PIPELINE"]

    # Model inference (fast — pipeline is already in memory)
    y_hat = int(pipe.predict(df)[0])
    proba = None
    if hasattr(pipe, "predict_proba"):
        proba = float(pipe.predict_proba(df)[:, 1][0])

    return jsonify({
        "prediction": "Churn" if y_hat == 1 else "No Churn",
        "probability": proba
    })



# ========== Metrics API ==========
@bp.get("/metrics")
def get_metrics():
    base_dir = current_app.config.get(
        "ARTIFACT_DIR",
        os.path.join(current_app.root_path, "artifacts")
    )

    mpath = os.path.join(base_dir, "metrics.json")

    if not os.path.exists(mpath):
        return jsonify({"error": "metrics.json not found. Run evaluation step."}), 404

    with open(mpath, "r", encoding="utf-8") as f:
        return jsonify(json.load(f)), 200








