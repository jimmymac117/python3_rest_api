"""
api.py
---

The REST Api for the Globoticket events database.
"""

from pathlib import Path

from fastapi import FastAPI
from starlette.staticfiles import StaticFiles

# the app object represents the REST API application that we'll be creating
# This is what's being referred to when we start the uvicorn server in runserver.py
app = FastAPI()

PROJECT_ROOT = Path(__file__).parent.parent

# We want to serve static files from the file system directly and mount the
# folder at URL "/"
app.mount("/", StaticFiles(directory=PROJECT_ROOT / "static", html=True))
