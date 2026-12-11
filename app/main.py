"""The main file for a Python Insecure App."""

import html

import requests
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from app import config

app = FastAPI(
    title="Try Hack Me",
    description="A sample project that will be hacked soon.",
    version="0.0.1337",
    debug=config.DEBUG,
)


@app.get("/", response_class=HTMLResponse)
async def try_hack_me(name: str | None = None):
    """
    Root endpoint that greets the user and provides a random text.

    Args:
        name (str, optional): Name of the user. Defaults to SUPER_SECRET_NAME.

    Returns:
        str: HTML content with a greeting and a public ip response.
    """
    try:
        # Get the public IP address from an external service
        public_ip_response = requests.get(config.PUBLIC_IP_SERVICE_URL, timeout=5)
        public_ip_response.raise_for_status()
    except requests.RequestException:
        public_ip = "Unknown"
    else:
        public_ip = public_ip_response.text
    name = name or config.SUPER_SECRET_NAME or ""
    # html.escape : le nom fourni par l'utilisateur est affiché comme du texte, jamais interprété
    content = (
        f"<h1>Hello, {html.escape(name)}!</h1>"
        f"<h2>Public IP: <code>{html.escape(public_ip)}</code></h2>"
    )
    # Réponse HTML directe : plus de rendu Jinja2 sur une chaîne contenant une entrée utilisateur (SSTI)
    return HTMLResponse(content)
