from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__)

# ------------------------------------------------------------------
# Constantes de validación y aprobación
# ------------------------------------------------------------------
NOTA_MINIMA = 10
NOTA_MAXIMA = 70
NOTA_APROBACION = 40
ASISTENCIA_MINIMA = 0
ASISTENCIA_MAXIMA = 100
ASISTENCIA_APROBACION = 75

# ------------------------------------------------------------------
# Registros almacenados en memoria (se pierden al detener el servidor)
# ------------------------------------------------------------------
historial_notas = []
historial_nombres = []


# ------------------------------------------------------------------
# Funciones de lógica (Ejercicio 1)
# ------------------------------------------------------------------
def calcular_promedio(notas):
    """Retorna el promedio de una lista de notas, redondeado a 1 decimal."""
    return round(sum(notas) / len(notas), 1)


def obtener_estado(promedio, asistencia):
    """Aprueba solo si el promedio es >= 40 y la asistencia es >= 75 %."""
    if promedio >= NOTA_APROBACION and asistencia >= ASISTENCIA_APROBACION:
        return "APROBADO"
    return "REPROBADO"


def convertir_numero(valor, nombre_campo, minimo, maximo, errores):
    """Convierte el texto recibido a número y valida su rango.
    Si hay un problema, agrega el mensaje a la lista de errores."""
    try:
        numero = float(valor.replace(",", "."))
    except (ValueError, AttributeError):
        errores.append(f"{nombre_campo}: debe ser un número.")
        return None
    if numero < minimo or numero > maximo:
        errores.append(f"{nombre_campo}: debe estar entre {minimo} y {maximo}.")
        return None
    return numero


# ------------------------------------------------------------------
# Funciones de lógica (Ejercicio 2)
# ------------------------------------------------------------------
def contar_letras(nombre):
    """Cuenta solo las letras del nombre (no considera espacios ni símbolos)."""
    return sum(1 for caracter in nombre if caracter.isalpha())


def nombre_mas_largo(nombres):
    """Retorna el nombre con más letras y su cantidad.
    Si hay empate, retorna todos los nombres empatados."""
    cantidades = [contar_letras(n) for n in nombres]
    maximo = max(cantidades)
    ganadores = [n for n, c in zip(nombres, cantidades) if c == maximo]
    return ganadores, maximo


# ------------------------------------------------------------------
# Rutas
# ------------------------------------------------------------------
@app.route("/")
def index():
    """Página principal con el menú de dos botones."""
    return render_template("index.html")


@app.route("/ejercicio/<int:numero>")
def ir_a_ejercicio(numero):
    """Ruta con parámetro por URL: redirige al ejercicio indicado.
    Si el ejercicio no existe, aborta la conexión con error 404."""
    if numero == 1:
        return redirect(url_for("ejercicio1"))
    if numero == 2:
        return redirect(url_for("ejercicio2"))
    abort(404)


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    promedio = None
    estado = None
    errores = []
    datos = {"nota1": "", "nota2": "", "nota3": "", "asistencia": ""}

    if request.method == "POST":
        # Se reciben los datos en el mismo orden en que el usuario los ingresa
        datos["nota1"] = request.form.get("nota1", "").strip()
        datos["nota2"] = request.form.get("nota2", "").strip()
        datos["nota3"] = request.form.get("nota3", "").strip()
        datos["asistencia"] = request.form.get("asistencia", "").strip()

        nota1 = convertir_numero(datos["nota1"], "Nota 1", NOTA_MINIMA, NOTA_MAXIMA, errores)
        nota2 = convertir_numero(datos["nota2"], "Nota 2", NOTA_MINIMA, NOTA_MAXIMA, errores)
        nota3 = convertir_numero(datos["nota3"], "Nota 3", NOTA_MINIMA, NOTA_MAXIMA, errores)
        asistencia = convertir_numero(datos["asistencia"], "Asistencia",
                                      ASISTENCIA_MINIMA, ASISTENCIA_MAXIMA, errores)

        if not errores:
            promedio = calcular_promedio([nota1, nota2, nota3])
            estado = obtener_estado(promedio, asistencia)
            historial_notas.append({
                "notas": [nota1, nota2, nota3],
                "asistencia": asistencia,
                "promedio": promedio,
                "estado": estado,
            })

    return render_template("ejercicio1.html", promedio=promedio, estado=estado,
                           errores=errores, datos=datos, historial=historial_notas)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    ganadores = None
    cantidad = None
    errores = []
    datos = {"nombre1": "", "nombre2": "", "nombre3": ""}

    if request.method == "POST":
        datos["nombre1"] = request.form.get("nombre1", "").strip()
        datos["nombre2"] = request.form.get("nombre2", "").strip()
        datos["nombre3"] = request.form.get("nombre3", "").strip()
        nombres = [datos["nombre1"], datos["nombre2"], datos["nombre3"]]

        for i, nombre in enumerate(nombres, start=1):
            if contar_letras(nombre) == 0:
                errores.append(f"Nombre {i}: debe contener al menos una letra.")
        if not errores and len({n.lower() for n in nombres}) < 3:
            errores.append("Los 3 nombres deben ser diferentes.")

        if not errores:
            ganadores, cantidad = nombre_mas_largo(nombres)
            historial_nombres.append({
                "nombres": nombres,
                "ganadores": ganadores,
                "cantidad": cantidad,
            })

    return render_template("ejercicio2.html", ganadores=ganadores, cantidad=cantidad,
                           errores=errores, datos=datos, historial=historial_nombres)


@app.route("/historial/<ejercicio>/limpiar", methods=["POST"])
def limpiar_historial(ejercicio):
    """Borra los registros en memoria del ejercicio indicado (via formulario POST)."""
    if ejercicio == "1":
        historial_notas.clear()
        return redirect(url_for("ejercicio1"))
    if ejercicio == "2":
        historial_nombres.clear()
        return redirect(url_for("ejercicio2"))
    abort(404)


@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
