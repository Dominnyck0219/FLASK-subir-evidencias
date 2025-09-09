from flask import Flask, render_template

app = Flask(__name__)

@app.route("/condicional")
def condicional():
    return render_template("condicional.html", equipo="fc")

if __name__ == "__main__":
    app.run(debug=True)
