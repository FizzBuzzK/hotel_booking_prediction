import os
import pandas as pd
from dash import register_page, dcc, html, Input, Output, callback
import plotly.express as px
import dash_bootstrap_components as dbc

register_page(__name__, path="/categorical", name="Categorical Plots")


CSV_PATH = os.getenv("DATASET_PATH", "/app/data/df_cleaned.csv")
df = pd.read_csv(CSV_PATH)




categorical_cols = [
    "hotel",
    "arrival_date_month",
    "meal",
    "country",
    "market_segment",
    "distribution_channel",
    "reserved_room_type",
    "deposit_type",
    "customer_type",
]


# ========== Layout ==========
layout = dbc.Container(
    [
        # Titles
        dbc.Row(
            dbc.Col(
                [
                    html.H1("Exploratory Data Analysis", className="mb-2 text-center"),
                    html.H2("Categorical Variable Charts", className="h4 text-muted text-center"),
                ],
                width=12,
            ),
            className="pt-3",
        ),

        # Dropdown
        dbc.Row(
            dbc.Col(
                dcc.Dropdown(
                    id="cat-col",
                    options=[{"label": c.replace("_", " ").title(), "value": c} for c in categorical_cols],
                    value=categorical_cols[0] if categorical_cols else None,
                    clearable=False,
                ),
                lg=6,
                md=8,
                sm=12,
                className="mx-auto mt-3",
            ),
            className="mb-2",
            justify="center",
        ),

        # Responsive Charts
        # Stack on small, side-by-side on lg+
        dbc.Row(
            [
                dbc.Col(
                    dbc.Card(
                        [
                            dbc.CardHeader("Bar Chart", className="fw-semibold"),
                            dbc.CardBody(
                                dcc.Loading(
                                    id="loading-bar",
                                    type="default",
                                    children=dcc.Graph(id="bar-chart", style={"height": "420px"}),
                                )
                            ),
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
                            dbc.CardHeader("Pie Chart", className="fw-semibold"),
                            dbc.CardBody(
                                dcc.Loading(
                                    id="loading-pie",
                                    type="default",
                                    children=dcc.Graph(id="pie-chart", style={"height": "420px"}),
                                )
                            ),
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
    ],
    fluid=True,
    className="px-3",
)


# ========== Callback 1 ==========
@callback(
    Output("bar-chart", "figure"),
    Output("pie-chart", "figure"),

    Input("cat-col", "value"),
)
def display_charts(cat_col):
    if cat_col is None or cat_col not in df.columns:
        return px.bar(), px.pie()

    # Count categories
    counts = df[cat_col].value_counts().reset_index()
    counts.columns = [cat_col, "count"]

    # 1) Bar chart
    bar_fig = px.bar(
        counts,
        x=cat_col,
        y="count",
        text="count",
        title=f"Bar Chart for {cat_col.replace('_',' ').title()}",
    )

    bar_fig.update_layout(
        xaxis_title=cat_col.replace("_", " ").title(),
        yaxis_title="Count",
        margin=dict(l=40, r=20, t=60, b=40),
        uniformtext_minsize=10,
        uniformtext_mode="hide",
    )

    bar_fig.update_traces(textposition="outside", cliponaxis=False)


    # 2) Pie chart
    pie_fig = px.pie(
        counts,
        names=cat_col,
        values="count",
        title=f"Pie Chart for {cat_col.replace('_',' ').title()}",
        hole=0.3,
    )

    pie_fig.update_traces(textinfo="percent+label")



    return bar_fig, pie_fig









