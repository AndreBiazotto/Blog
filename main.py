from flask import Flask, render_template
from posts import posts_bp

import os

app = Flask(__name__)
app.register_blueprint(posts_bp)

@app.route("/")
def home():
    return "Welcome to the Blog!"

if __name__ == "__main__":
    app.run(debug=True)