from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/calcular")
def calcular():
    cantidad = float(request.args.get("cantidad"))
    precio = float(request.args.get("precio"))
    subtotal = cantidad * precio
    return jsonify({"cantidad": cantidad, "precio": precio, "subtotal": subtotal})


app.run(host="0.0.0.0", port=5000)
