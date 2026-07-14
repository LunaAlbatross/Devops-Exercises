from flask import Flask
import os

app = Flask(__name__)

DATA_DIR = "/data"
FILE_PATH = os.path.join(DATA_DIR, "transactions.txt")

os.makedirs(DATA_DIR, exist_ok=True)

if not os.path.exists(FILE_PATH):
    with open(FILE_PATH, "w") as f:
        f.write("0")


@app.route("/")
def home():
    with open(FILE_PATH, "r") as f:
        count = f.read()

    return f"""
<h2>Payment Service</h2>
Transactions Stored: {count}
"""


@app.route("/pay")
def pay():
    with open(FILE_PATH, "r") as f:
        count = int(f.read())

    count += 1

    with open(FILE_PATH, "w") as f:
        f.write(str(count))

    return f"Transaction Successful! Total={count}"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
