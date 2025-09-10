from dash import html, dcc, register_page, callback, Input, Output, no_update
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import requests, os
from flask import request as flask_request


register_page(__name__, path="/metrics", name="Model Metrics")


# ========== Helper Function for API URL ==========
def _api_base() -> str:
    base = (os.getenv("API_BASE_URL") or "").strip()

    if base:
        return base.rstrip("/")
    
    return flask_request.host_url.rstrip("/")


# ========== KPI Card for Accuracy, ROC-AUC, Test Size ==========
def _kpi_card(title, value):
    return dbc.Card(
        [
            dbc.CardHeader(title, className="fw-semibold"),
            dbc.CardBody(html.H2(value, className="mb-0")),
        ],
        className="shadow-sm h-100",
    )


# ========== Classification Report Table ==========
def _report_table(report: dict):
    """
    Build a responsive table from a sklearn classification_report dict.
    Expected per-label dicts containing precision, recall, f1-score, support.
    """
    if not isinstance(report, dict):
        return html.Div()

    # Keep only rows that are dicts (skip "accuracy" float), then append summary rows if present
    rows = []
    
    summaries = []

    for label, vals in report.items():
        if isinstance(vals, dict):
            rows.append(
                [
                    str(label),

                    f"{float(vals.get('precision')):.2f}",
                    f"{float(vals.get('recall')):.2f}",
                    f"{float(vals.get('f1-score')):.2f}",

                    str(vals.get("support", "—")),
                ]
            )
            
        else:
            # For accuracy / macro avg / weighted avg
            summaries.append((str(label), vals))

    header = ["Label", "Precision", "Recall", "F1-score", "Support"]

    table = dbc.Table(
        [
            html.Thead(html.Tr(
                [html.Th(h) for h in header]
            )),

            html.Tbody(
                [html.Tr(
                    [html.Td(c) for c in row]
                    ) for row in rows
                ]
            ),
        ],

        bordered=True,
        hover=True,
        responsive=True,
        striped=True,
        className="mb-2",
    )

    # Append accuracy / macro avg / weighted avg if present (as a small list below table)
    extras = []

    for k, v in summaries:
        extras.append(html.Div([html.Strong(f"{k.title()}: "), f"{float(v):.2f}"]))
        
    extras_wrap = html.Div(extras, className="mt-2") if extras else html.Div()

    return html.Div([table, extras_wrap])


# ========== Layout ==========
layout = dbc.Container(
    [
        # Title
        dbc.Row(
            dbc.Col(
                [
                    html.H1("Machine Learning Model Evaluation", className="mb-2 text-center"),
                    html.P("Classification Model Metrics", className="mt-3 text-muted text-center"),
                ],
                width=12,
            ),
            className="pt-3",
        ),


        # KPIs
        dbc.Row(
            [
                dbc.Col(dbc.Card(id="kpi-acc", className="shadow-sm h-100"), xs=12, sm=6, md=4, className="mb-3"),
                dbc.Col(dbc.Card(id="kpi-auc", className="shadow-sm h-100"), xs=12, sm=6, md=4, className="mb-3"),
                dbc.Col(dbc.Card(id="kpi-n",   className="shadow-sm h-100"), xs=12, sm=6, md=4, className="mb-3"),
            ],
            className="mt-2",
            justify="start",
        ),


        # Confusion Matrix
        dbc.Row(
            dbc.Col(
                dbc.Card(
                    [
                        dbc.CardHeader("Confusion Matrix", className="fw-semibold"),
                        dbc.CardBody(
                            dcc.Loading(
                                id="loading-cm",
                                type="default",
                                children=dcc.Graph(id="cm-heatmap", style={"height": "520px"}),
                            )
                        ),
                    ],
                    className="shadow-sm",
                ),
                lg=12,
                md=12,
                sm=12,
                className="mb-4",
            ),
        ),


        # Classification Report
        dbc.Row(
            dbc.Col(
                dbc.Card(
                    [
                        dbc.CardHeader("Classification Report", className="fw-semibold"),
                        dbc.CardBody(dcc.Loading(id="loading-report", type="default", children=html.Div(id="clf-report-table"))),
                    ],
                    className="shadow-sm",
                ),
                lg=12,
                md=12,
                sm=12,
                className="mb-5",
            ),
        ),


        # Fetch and then store for later
        dcc.Loading(
            id="loading",
            type="default",
            children=[
                dcc.Interval(id="load-once", interval=200, n_intervals=0, max_intervals=1),
                dcc.Store(id="metrics-store"),
            ],
        ),

        # Metrics Explanations
        dbc.Row(
            dbc.Col(
                dbc.Card(
                    [
                        dbc.CardHeader("Metrics Explanations", className="fw-semibold"),
                        dbc.CardBody(
                            [
                                html.H5("1) Accuracy", className="mt-2"),
                                html.P("Overall correct predictions / total samples"),
                                html.P("- (TP + TN) / (TP + FP + TN + FN)"),
                                html.P("- Sensitive to class imbalance"),
                                html.Br(),

                                html.H5("2) ROC–AUC", className="mt-3"),
                                html.P("A single number summarizing the ROC curve."),
                                html.P("- Less sensitive to class imbalance"),
                                html.P("- 1.0 = Perfect classification"),
                                html.P("- 0.5 = No better than random guessing"),
                                html.P("- < 0.5 = Worse than random guessing"),
                                html.Br(),

                                html.H5("3) Confusion Matrix", className="mt-3"),
                                html.P("A table that is used to evaluate the performance of a classification model by comparing actual labels (ground truth) with the predicted labels."),
                                html.P("- True Positive (TP): Model predicts 1, actual is 1."),
                                html.P("- False Positive (FP): Model predicts 1, actual is 0."),
                                html.P("- True Negative (TN): Model predicts 0, actual is 0."),
                                html.P("- False Negative (FN): Model predicts 0, actual is 1."),
                                html.Br(),                                

                                html.H5("4) Classification Report", className="mt-3"),
                                html.P("Summary of key evaluation metrics for classification models (Precision, Recall, F1 Score, Support)"),
                                html.P("(Optional) Accuracy, Macro avg, and Weighted avg "),
                                html.Br(),

                                html.H6("Precision"),
                                html.P("Of all predicted positives, how many were actually positive?"),
                                html.P("- TP / (TP + FP)"),
                                html.Br(),

                                html.H6("Recall"),
                                html.P("Of all actual positives, how many did the model find?"),
                                html.P("- TP / (TP + FN) "),
                                html.Br(),

                                html.H6("F1 Score"),
                                html.P("Harmonic mean of Precision and Recall"),
                                html.P("- 2 * (precision * recall) / (precision + recall)"),
                                html.Br(),

                                html.H6("Support"),
                                html.P("Number of samples for that class in target testing data (y_test)"),
                                html.Br(),

                                html.H6("Macro avg"),
                                html.P("Average of Precision, Recall, and F1 for each class equally, no matter the number of samples"),
                                html.Br(),

                                html.H6("Weighted avg"),
                                html.P("Same as macro avg, but gives more weight to classes with more samples (adjusts for class imbalance) "),
                                html.Br(),                                
                            ]
                        ),
                    ],
                    className="shadow-sm",
                ),

                lg=12,
                md=12,
                sm=12,
                className="mb-4",
            )
        ),
    ],

    fluid=True,
    className="px-3",
)


# ========== Callback 1 ==========
@callback(
    Output("metrics-store", "data"),

    Input("load-once", "n_intervals"),
    
    prevent_initial_call=False,
)
def fetch_metrics(_):
    url = f"{_api_base()}/api/metrics"

    try:
        r = requests.get(url, timeout=10)

        if r.status_code == 200:
            return r.json()
        
        return no_update
    
    except Exception:
        return no_update


# ========== Callback 2 ==========
@callback(
    Output("kpi-acc", "children"),
    Output("kpi-auc", "children"),
    Output("kpi-n", "children"),
    Output("cm-heatmap", "figure"),
    Output("clf-report-table", "children"),

    Input("metrics-store", "data"),
)
def render_metrics(data):

    if not data:
        # Empty state
        empty_fig = go.Figure().update_layout(
            xaxis={"visible": False}, 
            yaxis={"visible": False}, 
            annotations=[dict(text="No metrics available.", showarrow=False)]
        )

        alert = dbc.CardBody(dbc.Alert("No metrics available.", color="secondary", className="mb-0"))

        return alert, alert, alert, empty_fig, html.Div()


    metr = data.get("metrics", {})
    meta = data.get("meta", {})
    classes = meta.get("classes", [])

    acc = metr.get("accuracy")
    auc = metr.get("roc_auc")
    cm = metr.get("confusion_matrix", [])
    report = metr.get("classification_report", {})


    # KPI cards content
    kpi_acc = [_kpi_card("Accuracy", f"{float(acc):.2f}")]
    kpi_auc = [_kpi_card("ROC AUC", f"{float(auc):.2f}")]
    kpi_size = [_kpi_card("Test Size", str(meta.get("n_test", "—")))]


    # Confusion Matrix heatmap
    fig = go.Figure(
        data = go.Heatmap(
            z=cm,
            x=[f"Pred {c}" for c in classes] if classes else None,
            y=[f"True {c}" for c in classes] if classes else None,
            text=cm if cm else None,
            texttemplate="%{text}" if cm else None,
            showscale=True,
            colorbar=dict(title="Count"),
        )
    )

    fig.update_layout(margin=dict(l=40, r=20, t=40, b=40))


    # Classification report table
    table = _report_table(report)


    return kpi_acc, kpi_auc, kpi_size, fig, table



