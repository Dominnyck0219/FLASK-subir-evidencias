from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hola_mundo():
    return "Hola mundo!"

@app.route("/bonito")
def hola_mundo_bonito():
    return """
    <html>
      <body>
        <h1>Saludos!!</h1>
        <p>Hola Mundo!!</p>
      </body>
    </html>
    """
@app.route("/primera")
def template_primera():
    return render_template("primera.html")

@app.route("/segunda")
def template_segunda():
    return render_template("segunda.html")

@app.route("/pedro")
def hola_nombre_pedro():
  return  render_template (template_name_or_list= "variables.html", nombre="pedro", curso="java")

@app.route("/variables")
def hola_nombre():
  return  render_template (template_name_or_list= "variables.html", nombre="ivan", curso="python")

@app.route("/expresiones")
def expresiones():
    nombre = "Juanito"
    apellido = "Pérez"
    color = "Azul"
    base = 5
    altura = 10

    return render_template(
        "expresiones.html",
        nombre=nombre,
        apellido=apellido,
        color=color,
        base=base,
        altura=altura
    )

@app.route("/expresiones2")
def expresiones2():
    kwargs = {
     "nombre" : "Robereto",
     "apellido" : "Rrea",
     "color" : "Verde",
     "base" : 2,
     "altura" : 7
    }
    return render_template("expresiones.html", **kwargs)

if __name__ == "__main__":
    app.run(debug=True)
