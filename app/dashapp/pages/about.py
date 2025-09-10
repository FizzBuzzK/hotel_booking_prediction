from dash import register_page, html, dcc
import dash_bootstrap_components as dbc


register_page(__name__, path="/about", name="About")


# ========== Layout ==========
layout = html.Div([

            # About section
            dbc.Container(
                [
                    dbc.Row(
                        dbc.Col(
                            [
                                html.H1("About This App", className="text-center mb-4"),

                                dcc.Markdown(
                                    """

                                    ### Introduction
                                    The hospitality industry faces a significant challenge: guest booking cancellations. Hotels often lose revenue, face inventory management issues, and struggle with demand forecasting when guests cancel at the last minute or fail to show up. Even a small percentage of cancellations can have a large financial impact, especially during peak seasons.
                                    Our Hotel Guest Booking Cancellation Prediction App helps hotels tackle this issue by using machine learning to predict the likelihood of a guest canceling their booking. With accurate predictions, hotels can take proactive measures such as dynamic pricing, overbooking strategies, or targeted guest engagement.

                                    ### Problem Definition
                                    - High cancellation rates: Guests frequently cancel or do not show up, leaving rooms empty.
                                    - Revenue loss: Empty rooms directly impact hotel profitability.
                                    - Operational inefficiency: Staff and resource allocation become harder to manage.
                                    - Poor forecasting: Inconsistent bookings make it difficult to forecast demand and optimize marketing campaigns.

                                    ### Our Solution
                                    This app combines the power of data science, Flask, and Dash into a simple and interactive platform:
                                    A Flask REST API backend that runs a trained machine learning model.
                                    A Plotly Dash frontend that provides an intuitive interface for hotel managers.
                                    Real-time predictions of whether a booking will be canceled, based on guest and reservation details.
                                    Visual dashboards for exploring data patterns, guest behavior, and model performance.

                                    ### Tech Stack
                                    This machine learning application predicts Hotel Guest Booking Cancellation.  
                                    It combines a Scikit-learn machine learning model and Flask API backend (for ML inference) with a **Plotly Dash** frontend (for interactive visualization and user input).

                                    - **Backend**: Flask REST API (serves predictions and metrics)
                                    - **Frontend**: Plotly Dash (multi-page dashboard with visualizations & inputs)
                                    - **Machine Learning**: Scikit-learn pipeline (preprocessing + model)
                                    - **Data Handling**: Pandas, NumPy
                                    - **Visualization**: Plotly Express
                                    - **Deployment Ready**: Dockerized, can run locally or on cloud (e.g., Google Cloud Run)

                                    ### Features
                                    - Explore dataset with tables and charts
                                    - Visualize categorical and numeric features
                                    - Input your own data and get a churn prediction
                                    - See model performance (accuracy, confusion matrix, classification report)

                                    ### Author
                                    Built by **[Euikyun Ko]**  
                                    - [GitHub](https://github.com/FizzBuzzK)  
                                    - [LinkedIn](https://www.linkedin.com/in/euikyun-ko-3b4549179/)

                                    ---
                                    """,

                                    style={"fontSize": "16px", "lineHeight": "1.6"},
                                ),
                            ],

                            width=12, lg=8, xl=6,
                        ),

                        className="justify-content-center",
                    ),

                ],

                fluid=True,
                className="px-3",
            ),  

            # Footer section
            dbc.Container(
                dbc.Row(
                    dbc.Col(
                        html.P(
                            "© 2025 Euikyun Ko | Built with Scikit-learn + Flask + Dash + Bootstrap",
                            className="text-center text-black m-0",
                        ),
                    )
                ),

                fluid=True,
                className="bg-light py-3 mt-auto",
            )
])


