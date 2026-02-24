from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

data_store = []

@app.route("/data", methods=["Post"])
def receive_data():
    content = request.json
    content["timestamp"] = datetime.now().isoformat()
    data_store.append(content)

    print("Received:", content)
    return jsonify({"Status": "received"})

@app.route("/devices", methods= ["GET"])
def list_devices():
    devices = list(set(entry["device_ip"] for entry in data_store))
    return jsonify({"active_devices": devices})

@app_route("/dashboard", methods=["GET"])
def dashboard():
    return jsonify(data_store)

if __name__ == "__main__":
    app.run(debug=True)
        

           
