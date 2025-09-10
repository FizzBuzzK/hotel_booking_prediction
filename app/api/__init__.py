from flask import Blueprint
bp = Blueprint("api", __name__)

# Ensure routes are registered
from . import routes  # noqa: E402,F401
