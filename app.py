from flask import Flask, request
from flask_cors import CORS
from helpers import get_next_id
import json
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

@app.post("/api/resources")
def create_resource():
  resource = request.get_json()

  if not resource:
    return {"error": "Request body must be JSON."}, 400

  if "title" not in resource:
    return {"error":"Title is a required field."}, 400

  new_resource = {"id": get_next_id(resources),"title": resource["title"], "status": resource["status"]}
  resources.append(new_resource)
  # with open("myResources.json", "w") as file:
  #   json.dump(resources, file)
  return resource, 201


