from flask import Flask, render_template, request, jsonify
import random
import string

app = Flask(__name__)


def generar_contrasena(longitud, mayusculas, numeros, simbolos):
    caracteres = string.ascii_lowercase

    if mayusculas:
        caracteres += string.ascii_uppercase
    if numeros:
        caracteres += string.digits
    if simbolos:
        caracteres += string.punctuation

    return ''.join(random.choices(caracteres, k=longitud))


@app.route("/")
def inicio():
    # Muestra la página principal
    return render_template("index.html")


@app.route("/generar", methods=["POST"])
def generar():
    # Recibe los datos del formulario web (en formato JSON)
    datos = request.get_json()

    longitud    = int(datos.get("longitud", 12))
    mayusculas  = datos.get("mayusculas", True)
    numeros     = datos.get("numeros", True)
    simbolos    = datos.get("simbolos", False)

    # Genera 3 contraseñas y las devuelve como JSON
    contrasenas = [generar_contrasena(longitud, mayusculas, numeros, simbolos) for _ in range(3)]

    return jsonify({"contrasenas": contrasenas})


if __name__ == "__main__":
    app.run(debug=True)  # debug=True recarga automático al guardar cambios
