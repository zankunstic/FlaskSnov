from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)

# Tukaj so shranjene igre.
datoteka = "igre.json"


def nalozi_igre():
    if os.path.exists(datoteka):
        with open(datoteka, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def shrani_igre():
    with open(datoteka, "w", encoding="utf-8") as f:
        json.dump(igre, f, ensure_ascii=False, indent=4)


igre = nalozi_igre()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        ime = request.form["ime"]
        ure = request.form["ure"]
        ocena = request.form["ocena"]

        nova_igra = {
            "ime": ime,
            "ure": ure,
            "ocena": ocena
        }

        igre.append(nova_igra)
        shrani_igre()

        return redirect("/")

    return render_template("index.html", igre=igre)


@app.route("/izbrisi/<int:stevilka>")
def izbrisi(stevilka):
    if 0 <= stevilka < len(igre):
        igre.pop(stevilka)
        shrani_igre()

    return redirect("/")


@app.route("/igra/<int:stevilka>")
def podrobnosti(stevilka):
    if 0 <= stevilka < len(igre):
        igra = igre[stevilka]
        return render_template("igra.html", igra=igra, stevilka=stevilka)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
