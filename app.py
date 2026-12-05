
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! Welcome to my sathwiks Application."

@app.route("/about")
def about():
    return "This is a Flask application deployed using Jenkins CI/CD."

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

