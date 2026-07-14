from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    app_name = os.getenv("APP_NAME", "Unknown")
    environment = os.getenv("ENVIRONMENT", "Unknown")
    db_password = os.getenv("DB_PASSWORD", "Not Found")

    return f"""
<h2>Payment Service</h2>
Application: {app_name}<br>
Environment: {environment}<br>
Database Password: {db_password}
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
