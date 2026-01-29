from flask import Flask, request, jsonify
from pymongo import MongoClient
from datetime import datetime
from flask import render_template

app = Flask(__name__)

# MongoDB connection
MONGO_URI = "mongodb+srv://techstax_user:Sk25022004#@techstax-cluster.kpzatcn.mongodb.net/?retryWrites=true&w=majority"
client = MongoClient(MONGO_URI)

db = client["techstax"]
collection = db["events"]

@app.route("/")
def home():
    return "Techstax Webhook Server Running"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    event_type = request.headers.get("X-GitHub-Event")

    author = "unknown"
    from_branch = ""
    to_branch = ""
    action = ""

    if event_type == "push":
        action = "PUSH"
        author = data.get("pusher", {}).get("name", "unknown")
        to_branch = data.get("ref", "").split("/")[-1]

    elif event_type == "pull_request":
        action = "PULL_REQUEST"
        author = data.get("sender", {}).get("login", "unknown")
        from_branch = data.get("pull_request", {}).get("head", {}).get("ref", "")
        to_branch = data.get("pull_request", {}).get("base", {}).get("ref", "")

    else:
        action = "MANUAL"

    record = {
        "author": author,
        "action": action,
        "from_branch": from_branch,
        "to_branch": to_branch,
        "timestamp": datetime.utcnow().isoformat()
    }

    collection.insert_one(record)
    return jsonify({"status": "stored"}), 200

@app.route("/ui")
def ui():
    return render_template("index.html")

@app.route("/events")
def get_events():
    events = list(collection.find({}, {"_id": 0}).sort("timestamp", 1))
    return jsonify(events)


if __name__ == "__main__":
    app.run(debug=True)
