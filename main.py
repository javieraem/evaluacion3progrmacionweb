from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def pagina_principal():
    return render_template('PagPrincipal.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    estado = None
    asistencia = None
    mensaje_error = None

    if request.method == 'POST':
        try:
            nota1 = float(request.form['nota1'])
            nota2 = float(request.form['nota2'])
            nota3 = float(request.form['nota3'])
            asistencia = float(request.form['asistencia'])

            if not (10 <= nota1 <= 70 and 10 <= nota2 <= 70 and 10 <= nota3 <= 70):
                mensaje_error = "Las notas deben estar entre 10 y 70."
            elif not (0 <= asistencia <= 100):
                mensaje_error = "La asistencia debe estar entre 0 y 100."
            else:
                promedio = (nota1 + nota2 + nota3) / 3

                if promedio >= 40 and asistencia >= 75:
                    estado = "Aprobado"
                else:
                    estado = "Reprobado"

        except ValueError:
            mensaje_error = "Debes ingresar solo números (usa punto para decimales)."

    return render_template(
        'ejercicio 1.html',
        promedio=promedio,
        estado=estado,
        asistencia=asistencia,
        mensaje_error=mensaje_error
    )


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombre_mas_largo = None
    cantidad_caracteres = None

    if request.method == 'POST':
        n1 = request.form.get('nombre1', '').strip()
        n2 = request.form.get('nombre2', '').strip()
        n3 = request.form.get('nombre3', '').strip()

        lista = [n1, n2, n3]

        if any(lista):
            nombre_mas_largo = max(lista, key=len)
            cantidad_caracteres = len(nombre_mas_largo)

    return render_template(
        'ejercicio 2.html',
        nombre_mas_largo=nombre_mas_largo,
        cantidad_caracteres=cantidad_caracteres
    )


if __name__ == '__main__':
    app.run(debug=True)

