import dash
from dash import html, dcc, Input, Output, State
import dash_bootstrap_components as dbc

# Toggle mobile collapse
from dash import ctx


def init_dash(server):
    app = dash.Dash(
        __name__,
        server=server,
        use_pages=True,
        suppress_callback_exceptions=True,
        title="Booking Predictor",
        external_stylesheets=[dbc.themes.BOOTSTRAP],  # Enable Bootstrap
    )


    # Ensure other pages register (e.g., predict, dataset, etc.)
    from .pages import predict  # noqa: F401


    # ========== Navbar (responsive + collapsible) ==========
    navbar = dbc.Navbar(
        dbc.Container(
            [
                # Brand (Logo Link)
                html.A(
                    dbc.NavbarBrand("Booking Predictor", className="mb-0 h4"),
                    href="/",
                    className="my-navbar navbar-brand-link",
                ),


                # Toggler for collapse on mobile
                dbc.NavbarToggler(id="navbar-toggler", n_clicks=0),


                # Collapsible Nav links
                dbc.Collapse(
                    dbc.Nav(
                        [
                            # No need for manual "active" class callback.
                            # dbc.NavLink(active="exact") handles the active state automatically.
                            dbc.NavLink("Home", href="/", id="link-home", active="exact"),
                            dbc.NavLink("About", href="/about", id="link-about", active="exact"),
                            dbc.NavLink("Dataset", href="/dataset", id="link-data", active="exact"),
                            dbc.NavLink("Numerics", href="/numeric", id="link-num", active="exact"),
                            dbc.NavLink("Categoricals", href="/categorical", id="link-cat", active="exact"),
                            dbc.NavLink("Prediction", href="/predict", id="link-predict", active="exact"),
                            dbc.NavLink("Evaluation", href="/metrics", id="link-metrics", active="exact"),
                        ],
                        className="ms-auto",
                        navbar=True,
                        pills=True,  # nice pill style for active
                    ),
                    id="navbar-collapse",
                    is_open=False,
                    navbar=True,
                ),
            ],
            fluid=True,
        ),

        color="light",
        dark=False,
        className="my-navbar",
    )




    # ========== Layout ==========
    app.layout = dbc.Container(
        [
            dcc.Location(id="url"),
            navbar,
            html.Div(dash.page_container, className="pt-3 pb-4"),
        ],
        fluid=True,
        className="px-0",  # edge-to-edge navbar
    )



    # ========== Callback 1 ==========

    # Toggle mobile collapse
    @app.callback(
        Output("navbar-collapse", "is_open"),

        Input("navbar-toggler", "n_clicks"),
        Input("url", "pathname"),

        State("navbar-collapse", "is_open"),
        prevent_initial_call=True,
    )
    def control_navbar(n_clicks, pathname, is_open):
        trigger = ctx.triggered_id

        if trigger == "navbar-toggler":    # User tapped the hamburger? toggle
            return not is_open
        
        # User navigated to a new page? always close
        return False
    

    return app



