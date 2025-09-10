import os
import pandas as pd
from dash import register_page, html, dcc, dash_table
import dash_bootstrap_components as dbc

register_page(__name__, path="/dataset", name="Dataset")


# ========== Layout ==========
def layout():
    CSV_PATH = os.getenv("DATASET_PATH", "/app/data/df_cleaned.csv")
    df = pd.read_csv(CSV_PATH).head(1000)

    table = dash_table.DataTable(
        columns=[{"name": c, "id": c} for c in df.columns],

        data=df.to_dict("records"),

        page_size=50,

        sort_action="native",   # Include sorting feature in the table

        style_table={
            "overflowX": "auto",   # Horizontal scroll on small screens
            "width": "100%",
        },

        style_cell={
            "padding": "8px",
            "fontSize": "14px",
            "whiteSpace": "nowrap",
            "textAlign": "left",
            "minWidth": "100px",
            "width": "100px",
            "maxWidth": "240px",
        },

        fixed_rows={"headers": True},

        style_header={
            "fontWeight": "600",
            "backgroundColor": "#f8f9fa",
        },

        style_data_conditional=[
            {
                "if": {"column_type": "text"},
                "whiteSpace": "normal",
            }
        ],
    )

    return dbc.Container(
        [
            dbc.Row(
                dbc.Col(
                    html.H1("Dataset Overview", className="text-center my-4"),
                    width=12
                )
            ),

            # Data overview card
            dbc.Row(
                dbc.Col(
                    dbc.Card(
                        dbc.CardBody(
                            [
                                html.H4("Data Overview", className="card-title"),
                                dcc.Markdown(
                                    """
                                    This application uses the **Hotel Booking Demand Dataset**, which contains real booking records from two hotels:

                                    - **City Hotel** (urban location)  
                                    - **Resort Hotel** (vacation destination)  

                                    **Key facts:**
                                    - **Rows:** 119,390 bookings  
                                    - **Columns:** 32 features describing booking details, guests, and stay info    
                                    - **Target variable:** `is_canceled` → whether the booking was canceled (1) or honored (0)
                                    - **Features:** The dataset includes both **numeric features** (lead time, nights, guests) and **categorical features** (hotel type, country, meal plan, channel).
                                    - **Note:** 
                                    `lead_time` -> The number of days between booking and arrival, useful for understanding booking patterns and planning.
                                    `arrival_date_month` -> The month of arrival, allowing seasonal pattern insights.
                                    `adults` -> Number of adults per booking, useful for assessing typical group sizes.
                                    `stays_in_weekend_nights` -> Number of weekend nights booked, indicating weekend popularity.
                                    `stays_in_week_nights` -> Number of weekday nights booked, providing insights into weekday occupancy.
                                    """
                                ),
                            ]
                        ),

                        className="mb-4 shadow-sm",
                    ),

                    width=12,
                )
            ),


            # Data source card
            dbc.Row(
                dbc.Col(
                    dbc.Card(
                        dbc.CardBody(
                            [
                                html.H4("Data Source", className="card-title"),
                                dcc.Markdown(
                                    """
                                    The dataset is publicly available from:  
                                    - **Kaggle:** [Hotel Booking Demand Dataset](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)  
                                    - **Published in:** the article “Hotel Booking Demand Datasets” 
                                    written by Nuno Antonio, Ana Almeida, and Luis Nunes for Data in Brief, Volume 22, February 2019.
                                    - **Note:** The dataset was preprocessed for this app (data wrangling).
                                    """
                                ),
                            ]
                        ),

                        className="mb-4 shadow-sm",
                    ),

                    width=12,
                )
            ),



            # Why it matters card
            dbc.Row(
                dbc.Col(
                    dbc.Card(
                        dbc.CardBody(
                            [
                                html.H4("Why this dataset?", className="card-title"),
                                dcc.Markdown(
                                    """
                                    Hotel booking cancellations are a major business challenge.  
                                    Predicting churn helps hotels:

                                    - Improve demand forecasting  
                                    - Optimize overbooking strategies  
                                    - Reduce revenue loss  
                                    - Enhance customer service
                                    """
                                ),
                            ]
                        ),

                        className="mb-4 shadow-sm",
                    ),

                    width=12,
                )
            ),



            # Title
            dbc.Row(
                dbc.Col(
                    html.H1("Dataset Preview", className="mb-3 text-center"),
                    width=12,
                ),
                className="pt-3",
                justify="center",
            ),



            # Data Table
            dbc.Row(
                dbc.Col(
                    dbc.Card(
                        [
                            dbc.CardHeader(
                                "First 1,000 rows (sortable)", className="fw-semibold"
                            ),

                            dbc.CardBody(
                                dcc.Loading(
                                    id="dataset-loading",
                                    type="default",
                                    children=table,
                                )
                            ),
                        ],

                        className="shadow-sm",
                    ),
                    
                    lg=12,
                    md=12,
                    sm=12,
                ),

                className="mb-4",
                justify="center",
            ),
        ],

        fluid=True,
        className="px-3",
    )

