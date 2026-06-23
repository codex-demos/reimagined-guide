from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)

CORS(app, origins=["http://localhost:5173"])


@app.route("/")
def home():
  return {"message": "Flask is listening!"}


@app.get("/health")
def health():
  return {"healthy": True}

resources = [
  {"id": 1, "title": "Notes","status": "ready"},
  {"id": 2, "title": "Plans and Tests","status": "review"},
  {"id": 3, "title": "This is data","status": "done"},
]


@app.get("/api/resources")
def get_resources():
  return resources

