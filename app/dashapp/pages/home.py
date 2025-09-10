from dash import register_page, html, dcc
import dash_bootstrap_components as dbc


register_page(__name__, path="/", name="Home")


# ========== Layout ==========
layout = html.Div([   
            dbc.Container(
                [
                    # Hero
                    dbc.Row(
                        dbc.Col(
                            html.Div(
                                className="home-hero",
                                children=[
                                    html.H1(
                                        "Hotel Booking Cancellation Predictor",
                                        className="hero-title",
                                    ),

                                    html.P(
                                        "An interactive machine learning web app that predicts whether a hotel "
                                        "booking will be canceled. Powered by Flask API, Scikit-learn, and Plotly Dash.",
                                        className="hero-subtitle",
                                    ),

                                    html.Div(
                                        className="hero-buttons",
                                        children=[
                                            dcc.Link("Get Started →", href="/predict", className="hero-btn primary"),
                                            dcc.Link("Learn More", href="/about", className="hero-btn"),
                                        ],
                                    ),
                                ],
                            ),
                            width=12,
                        ),
                        className="mt-3",
                    ),

                    html.Hr(className="my-5"),
                ], 
            
                fluid=True,
                className="px-3",
            ),

            # Footer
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
                className="bg-light py-3 mt-auto",  # dark background + spacing
            ),
])


