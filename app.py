
from flask import Flask, jsonify

app = Flask(__name__)

steckdose = {
    "name": "Smart Plug",
    "eingeschaltet": False
}


@app.get("/")
def startseite():
    return "SmartNetworkSolutions Control Center"


@app.get("/api/steckdose")
def geraetestatus():
    return jsonify(steckdose)


@app.post("/api/steckdose/umschalten")
def steckdose_umschalten():
    steckdose["eingeschaltet"] = not steckdose["eingeschaltet"]
    return jsonify(steckdose)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)