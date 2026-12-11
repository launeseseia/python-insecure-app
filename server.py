import ipaddress
import sqlite3
import subprocess

from flask import Flask, abort, request

app = Flask(__name__)


@app.route("/user")
def get_user():
    user_id = request.args.get("id")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # Requête paramétrée : la valeur est transmise séparément, jamais concaténée au SQL
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return cursor.fetchall()


@app.route("/ping")
def ping_host():
    target = request.args.get("ip", "")
    # Validation stricte : ipaddress refuse tout ce qui n'est pas une IPv4/IPv6 valide
    try:
        ip = ipaddress.ip_address(target)
    except ValueError:
        abort(400, "Invalid IP address")

    # Liste d'arguments + shell=False : aucun interpréteur shell, donc pas d'injection de commande.
    # Suppression justifiée : l'entrée est validée par ipaddress ci-dessus.
    subprocess.run(["ping", "-c", "1", str(ip)], shell=False, timeout=5, check=False)  # nosemgrep
    return "Ping triggered"


if __name__ == "__main__":
    app.run(port=5000)
