import os
import pandas as pd
from dash import register_page, dcc, html, Input, Output, callback
import plotly.express as px
import dash_bootstrap_components as dbc

register_page(__name__, path="/numeric", name="Numeric Plots")


CSV_PATH = os.getenv("DATASET_PATH", "/app/data/df_cleaned.csv")
df = pd.read_csv(CSV_PATH)


numeric_cols = [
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


# ========== Layout ==========
layout = dbc.Container(
    [
        # Title
        dbc.Row(
            dbc.Col(
                [
                    html.H1("Exploratory Data Analysis", className="text-center mb-2"),
                    html.H2("Numeric Variable Plots", className="h4 text-muted text-center"),
                ],
                width=12,
            ),
            className="pt-3",
        ),

        # Dropdown
        dbc.Row(
            dbc.Col(
                dcc.Dropdown(
                    id="num-col",
                    options=[{"label": c.replace("_", " ").title(), "value": c} for c in numeric_cols],
                    value=numeric_cols[0] if numeric_cols else None,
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

        # Responsive Charts row
        # Stacked on mobile, side-by-side on md+
        dbc.Row(
            [
                dbc.Col(
                    dbc.Card(
                        [
                            dbc.CardHeader("Histogram", className="fw-semibold"),

                            dbc.CardBody(
                                dcc.Loading(
                                    id="loading-hist",
                                    type="default",
                                    children=dcc.Graph(id="histogram", style={"height": "420px"}),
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
                            dbc.CardHeader("Violin Plot", className="fw-semibold"),

                            dbc.CardBody(
                                dcc.Loading(
                                    id="loading-violin",
                                    type="default",
                                    children=dcc.Graph(id="violinplot", style={"height": "420px"}),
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
    Output("histogram", "figure"),
    Output("violinplot", "figure"),

    Input("num-col", "value"),
)
def display_charts(num_col):
   
    # 1) Histogram
    hist_fig = px.histogram(
        df,
        x=num_col,
        nbins=10,
        title=f"Histogram of {num_col.replace('_', ' ').title()}",
    )

    hist_fig.update_layout(
        xaxis_title=num_col.replace("_", " ").title(),
        yaxis_title="Frequency",
        margin=dict(l=40, r=20, t=60, b=40),
    )

    # 2) Violin plot
    violin_fig = px.violin(
        df,
        y=num_col,
        box=True,
        title=f"Violin Plot of {num_col.replace('_', ' ').title()}",
    )

    violin_fig.update_layout(
        yaxis_title=num_col.replace("_", " ").title(),
        margin=dict(l=40, r=20, t=60, b=40),
    )


    return hist_fig, violin_fig


