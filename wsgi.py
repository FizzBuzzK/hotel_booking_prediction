from app import create_app
from app.dashapp import init_dash

server = create_app()
dash_app = init_dash(server)


