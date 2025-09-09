from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/formulario", methods = ["GET", "POST"])
def home():
    if request.method == "POST":
        info.formulario = request.form.get("contenido")
        print(info_formulario)
    return render_template("formulario.html")

if __name__ == "__main__":
    app.run(debug=True)
