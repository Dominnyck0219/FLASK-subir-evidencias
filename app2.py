from flask import Flask, render_template

app = Flask(__name__)
class pelicula:
    def __init__(self, nombre, ano, protagonista):
        self.nombre = nombre
        self.ano = ano
        self.protagonista = protagonista  



@app.route("/estructuras")
def estructura_datos():
    peliculas = [
        "cars 1",
        "cars 2",
        "cars 3"
    ]

    carros = {
        "nombre": "Cars 1",
        "ano": 2006,
        "protagonista": "Rayo McQueen"
    }

    carros2 = pelicula("Cars 2", "2011", "Sir Tom Mate")
    
    
    return render_template("estructuras.html", movies=peliculas, destacada=carros, infravalorada=carros2)
    

if __name__ == "__main__":
    app.run(debug=True)
