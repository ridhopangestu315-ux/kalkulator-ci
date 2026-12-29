
from flask import Flask, render_template, request

from src.kalkulator import (
    penjumlahan,
    pengurangan,
    perkalian,
    pembagian
)

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/hitung", methods=["POST"])
def hitung():
    angka1 = request.form.get("angka1")
    angka2 = request.form.get("angka2")
    operasi = request.form.get("operasi")

    try:
        angka1 = float(angka1)
        angka2 = float(angka2)

    except (TypeError, ValueError):
        return render_template(
            "index.html",
            error="Input harus berupa angka!"
        )

    try:
        if operasi == "tambah":
            hasil = penjumlahan(angka1, angka2)

        elif operasi == "kurang":
            hasil = pengurangan(angka1, angka2)

        elif operasi == "kali":
            hasil = perkalian(angka1, angka2)

        elif operasi == "bagi":
            hasil = pembagian(angka1, angka2)

        else:
            return render_template(
                "index.html",
                error="Operasi tidak valid!"
            )

    except ValueError as error:
        return render_template(
            "index.html",
            error=str(error)
        )

    return render_template("index.html", hasil=hasil)


if __name__ == "__main__":
    app.run(debug=False)
