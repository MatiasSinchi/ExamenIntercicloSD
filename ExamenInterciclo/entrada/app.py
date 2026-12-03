import requests
from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/subtotal")
def subtotal():
    cantidad = request.args.get("cantidad")
    precio = request.args.get("precio")
    r = requests.get("http://procesador:5000/calcular", params={"cantidad": cantidad, "precio": precio})
    return jsonify(r.json())


app.run(host="0.0.0.0", port=8000)
