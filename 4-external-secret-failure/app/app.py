from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    password = os.getenv("DB_PASSWORD")

    if not password:
        return "Database password not found", 500

    return "Application Started Successfully"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
