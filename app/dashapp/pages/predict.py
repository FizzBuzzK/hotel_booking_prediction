import os, requests, pandas as pd
from flask import request as flask_request, current_app
from dash import html, dcc, callback, Input, Output, State, register_page
import dash_bootstrap_components as dbc


register_page(__name__, path="/predict", name="Predict")


NUMERIC_COLS = [
    "lead_time",
    "stays_in_weekend_nights",
    "stays_in_week_nights",
    "adults",
    "children",
    "babies",
    "previous_cancellations",
    "previous_bookings_not_canceled",
    "booking_changes",
    "days_in_waiting_list",
    "required_car_parking_spaces",
    "total_of_special_requests",
]

CATEGORICAL_COLS = [
    "hotel",
    "arrival_date_month",
    "meal",
    "country",
    "market_segment",
    "distribution_channel",
    "is_repeated_guest",
    "reserved_room_type",
    "assigned_room_type",
    "deposit_type",
    "customer_type",
]

ALL = NUMERIC_COLS + CATEGORICAL_COLS


# ========== Numeric Input Form ==========
def _num_input(id_, label):
    # Bootstrap form group with label + input
    return dbc.FormFloating(
        [
            dbc.Input(
                id=id_,
                type="number",
                min=0,
                max=1000,
                placeholder=" ",    # Required for floating layout; not shown
            ),
            dbc.FormText("Enter a number between 0 and 1000."),
            dbc.Label(label),
        ],
        className="mb-3",
    )


# ========== Categorical Input Form ==========
def _cat_dropdown(id_, label, options, value=None):
    return dbc.FormFloating(
        [
            dbc.Select(
                id=id_,
                options=[{"label": o, "value": o} for o in options],
                value=value # If value is not None else "",
            ),

            dbc.Label(label),  
        ],
        className="mb-3",
    )



# Default values for categorical features
CAT_DEFAULTS = {
    "hotel": ["City Hotel", "Resort Hotel"],
    "arrival_date_month": ["January", "February", "March", "April", "May", "June",
                           "July", "August", "September", "October", "November", "December"],
    "meal": ["BB", "HB", "FB", "SC"],
    "country": ['ABW', 'AGO', 'AIA', 'ALB', 'AND', 'ARE', 'ARG', 'ARM', 'ASM', 'ATA', 
                  'ATF', 'AUS', 'AUT', 'AZE', 'BDI', 'BEL', 'BEN', 'BFA', 'BGD', 'BGR', 
                  'BHR', 'BHS', 'BIH', 'BLR', 'BOL', 'BRA', 'BRB', 'BWA', 'CAF', 'CHE', 
                  'CHL', 'CHN', 'CIV', 'CMR', 'CN', 'COL', 'COM', 'CPV', 'CRI', 'CUB', 
                  'CYM', 'CYP', 'CZE', 'DEU', 'DJI', 'DMA', 'DNK', 'DOM', 'DZA', 'ECU', 
                  'EGY', 'ESP', 'EST', 'ETH', 'FIN', 'FJI', 'FRA', 'FRO', 'GAB', 'GBR', 
                  'GEO', 'GGY', 'GHA', 'GIB', 'GLP', 'GNB', 'GRC', 'GTM', 'GUY', 'HKG', 
                  'HND', 'HRV', 'HUN', 'IDN', 'IMN', 'IND', 'IRL', 'IRN', 'IRQ', 'ISL', 
                  'ISR', 'ITA', 'JAM', 'JEY', 'JOR', 'JPN', 'KAZ', 'KEN', 'KHM', 'KIR', 
                  'KNA', 'KOR', 'KWT', 'LAO', 'LBN', 'LBY', 'LCA', 'LIE', 'LKA', 'LTU', 
                  'LUX', 'LVA', 'MAC', 'MAR', 'MCO', 'MDG', 'MDV', 'MEX', 'MKD', 'MLI', 
                  'MLT', 'MMR', 'MNE', 'MOZ', 'MRT', 'MUS', 'MWI', 'MYS', 'MYT', 'NAM', 
                  'NCL', 'NGA', 'NIC', 'NLD', 'NOR', 'NPL', 'NZL', 'OMN', 'PAK', 'PAN', 
                  'PER', 'PHL', 'PLW', 'POL', 'PRI', 'PRT', 'PRY', 'PYF', 'QAT', 'ROU', 
                  'RUS', 'RWA', 'SAU', 'SDN', 'SEN', 'SGP', 'SLE', 'SLV', 'SMR', 'SRB', 
                  'STP', 'SUR', 'SVK', 'SVN', 'SWE', 'SYC', 'SYR', 'TGO', 'THA', 'TJK', 
                  'TMP', 'TUN', 'TUR', 'TWN', 'TZA', 'UGA', 'UKR', 'UMI', 'URY', 'USA', 
                  'UZB', 'VEN', 'VGB', 'VNM', 'ZAF', 'ZMB', 'ZWE'], 
    "market_segment": ["Direct", "Online TA", "Offline TA/TO", "Groups", "Corporate"],
    "distribution_channel": ["TA/TO", "Direct", "Corporate", "GDS"],
    "is_repeated_guest": ["Yes", "No"],
    "reserved_room_type": list("ABCDEFGH"),
    "assigned_room_type": list("ABCDEFGH"),
    "deposit_type": ["No Deposit", "Non Refund", "Refundable"],
    "customer_type": ["Transient", "Transient-Party", "Contract", "Group"],
}


# ========== Build numeric input forms using helper function ==========
num_inputs = [_num_input(f"num-{c}", c.replace("_", " ").title()) for c in NUMERIC_COLS]


# ========== Build categorical input forms using helper function ==========
cat_inputs = [
    _cat_dropdown(
        f"cat-{c}",
        c.replace("_", " ").title(),
        CAT_DEFAULTS.get(c, []),
        (CAT_DEFAULTS.get(c, [""])[0] if CAT_DEFAULTS.get(c) else None),
    ) for c in CATEGORICAL_COLS
]

# ========== Layout ==========
layout = dbc.Container(
    [
        # Title
        dbc.Row(
            dbc.Col(
                html.H1("Hotel Customer Cancellation Predictor", className="mb-2 text-center"),
                width=12,
            ),
            className="pt-3",
        ),

        # Inputs row: numeric (left) / categorical (right)
        dbc.Row(
            [
                dbc.Col(
                    dbc.Card(
                        [
                            dbc.CardHeader("Numeric Inputs", className="fw-semibold"),
                            dbc.CardBody(dbc.Form(num_inputs)),
                        ],
                        className="shadow-sm",
                    ),
                    lg=6,
                    md=12,
                    sm=12,
                    className="mb-4",
                ),

                dbc.Col(
                    dbc.Card(
                        [
                            dbc.CardHeader("Categorical Inputs", className="fw-semibold"),
                            dbc.CardBody(dbc.Form(cat_inputs)),
                        ],
                        className="shadow-sm",
                    ),
                    lg=6,
                    md=12,
                    sm=12,
                    className="mb-4",
                ),
            ],
            className="mt-2",
        ),

        # Predict button
        dbc.Row(
            dbc.Col(
                dbc.Button("Predict", id="btn-predict", n_clicks=0, size="lg", className="w-100"),
                lg=6,
                md=8,
                sm=12,
                className="mx-auto mb-4",
            ),
            justify="center",
        ),

        # Result card
        dbc.Row(
            dbc.Col(
                dbc.Card(
                    [
                        dbc.CardHeader("[ Prediction Result ]", className="fw-semibold"),
                        dbc.CardBody(
                            dcc.Loading(
                                id="loading",
                                type="default",
                                children=html.Pre(
                                    id="predict-output",
                                    style={"marginTop": "8px", "fontSize": "16px", "whiteSpace": "pre-wrap"},
                                ),
                            )
                        ),
                    ],
                    className="shadow-sm",
                ),
                lg=8,
                md=10,
                sm=12,
                className="mx-auto mb-5",
            ),
            justify="center",
        ),
    ],
    fluid=True,
    className="px-3",
)


# ========== Helper Function for API URL ==========
def _api_base() -> str:
    base = (os.getenv("API_BASE_URL") or "").strip()

    if base:
        return base.rstrip("/")
    
    return flask_request.host_url.rstrip("/")


# ========== Helper Function for converting data ==========
def _to_df(payload: dict) -> pd.DataFrame:
    row = {}

    for f in NUMERIC_COLS:
        v = payload.get(f, None)

        if v in (None, ""):
            raise ValueError(f"Missing numeric: {f}")
        
        row[f] = float(v)

    for f in CATEGORICAL_COLS:
        v = payload.get(f, None)

        if v in (None, ""):
            raise ValueError(f"Missing categorical: {f}")
        
        row[f] = str(v)

    return pd.DataFrame([row], columns=ALL)


# ========== Callback 1 ==========
@callback(
    Output("predict-output", "children"),

    Input("btn-predict", "n_clicks"),

    [State(f"num-{c}", "value") for c in NUMERIC_COLS]
    + [State(f"cat-{c}", "value") for c in CATEGORICAL_COLS],

    prevent_initial_call=True,
)
def on_predict(n_clicks, *values):
    payload = {k: v for k, v in zip(ALL, values)}


    # Client-side validation
    missing = [k for k, v in payload.items() if v in (None, "")]
    if missing:
        return f"Please input all fields. Missing: {missing}"

    if payload["stays_in_weekend_nights"] == 0 and payload["stays_in_week_nights"] == 0:
        return "Please input at least one stay night (stays_in_week_nights, stays_in_weekend_nights)"

    if payload["adults"] == 0:
        return "Please input at least one adult"


    # Plan A) HTTP POST to Flask API
    url = f"{_api_base()}/api/predict"

    try:
        resp = requests.post(url, json=payload, timeout=10)

        try:
            data = resp.json()
        except Exception:
            data = {"error": f"Non-JSON response (status {resp.status_code})"}

        if resp.ok and "error" not in data:
            prob = data.get("probability")
            prob_txt = "None" if prob is None else f"{prob:.3f}"

            return f"- Prediction: Guest {data['prediction']}\n- Probability: {prob_txt}"
        
    except Exception:
        pass  # fall back to Plan B


    # Plan B) Local inference (No HTTP Request)
    try:
        df = _to_df(payload)
        pipe = current_app.config["PIPELINE"]
        y = int(pipe.predict(df)[0])
        proba = None

        if hasattr(pipe, "predict_proba"):
            proba = float(pipe.predict_proba(df)[:, 1][0])

        prob_txt = "None" if proba is None else f"{proba:.3f}"

        return f"- Prediction: {'Churn' if y == 1 else 'No Churn'}\n- Probability: {prob_txt}"
    
    except Exception as e:
        return f"Error: {e}"
    


