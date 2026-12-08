
def penjumlahan(angka1, angka2):
    return angka1 + angka2


def pengurangan(angka1, angka2):
    return angka1 - angka2


def perkalian(angka1, angka2):
    return angka1 * angka2


def pembagian(angka1, angka2):
    if angka2 == 0:
        raise ValueError("Tidak bisa membagi dengan nol")

    return angka1 / angka2
