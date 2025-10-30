from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
app.secret_key = "OODA"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/resultado", methods=["POST"])
def calcu():
    peso = float(request.form.get("peso"))
    altura = float(request.form.get("altura"))

    imc = peso / (altura ** 2)

    if imc < 18.5:
        niv = "Bajo peso"
    elif imc < 25.0:
        niv = "Peso normal"
    elif imc < 30.0:
        niv = "Sobrepeso"
    elif imc < 35.0:
        niv = "Obesidad clase 1"
    elif imc < 40.0:
        niv = "Obesidad clase 2"
    else:
        niv = "Obesidad clase 3 (mórbida)"

    return render_template("resultado.html", v1=round(imc, 2), v2=niv)

if __name__ == '__main__':
    app.run(debug=True)