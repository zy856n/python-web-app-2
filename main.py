from flask import Flask
from flask import render_template
from flask import url_for
import json
import os

app = Flask(__name__)

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))

@app.route("/")
def index():
    json_url = os.path.join(SITE_ROOT, "data", "products.json")
    with open(json_url) as f:
        data = json.load(f)

    return render_template('index.html', products=data)

if __name__ == "__main__":
    app.run(debug=True)