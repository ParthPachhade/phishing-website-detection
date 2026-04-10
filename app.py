import os
import pickle
import re
from pathlib import Path

from flask import Flask, render_template, request

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent


def load_pickle(filename: str):
    with open(BASE_DIR / filename, "rb") as file:
        return pickle.load(file)


vector = load_pickle("vectorizer.pkl")
model = load_pickle("phishing.pkl")


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        if not url:
            return render_template("index.html", predict="Please enter a URL.")

        cleaned_url = re.sub(r"^https?://(www\.)?", "", url)
        prediction = model.predict(vector.transform([cleaned_url]))[0]

        if prediction == "bad":
            message = "This is a phishing website."
        elif prediction == "good":
            message = "This website looks safe."
        else:
            message = "Something went wrong."

        return render_template("index.html", predict=message)

    return render_template("index.html")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)

    
