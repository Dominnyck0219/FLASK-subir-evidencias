from flask import Flask, render_template

app = Flask(__name__)

@app.route("/forloop")
def forloop():
    winners = [
        "Lionel Messi — 8 títulos",
        "Cristiano Ronaldo — 5 títulos",
        "Michel Platini — 3 títulos",
        "Johan Cruyff — 3 títulos",
        "Marco van Basten — 3 títulos",
        "Franz Beckenbauer — 2 títulos",
        "Ronaldo Nazário — 2 títulos",
        "Alfredo Di Stéfano — 2 títulos"
    ]

    equipos = [
        "Real Madrid — 15 títulos",
        "AC Milan — 7 títulos",
        "Liverpool — 6 títulos",
        "Bayern Múnich — 6 títulos",
        "FC Barcelona — 5 títulos",
        "Ajax — 4 títulos",
        "Manchester United — 3 títulos",
        "Inter de Milán — 3 títulos"
    ]

    return render_template("forloop.html", winners=winners, equipos=equipos)

if __name__ == "__main__":
    app.run(debug=True)
