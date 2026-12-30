
import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_halaman_utama(client):
    response = client.get("/")
    assert response.status_code == 200


def test_penjumlahan_web(client):
    response = client.post("/hitung", data={
        "angka1": "10",
        "angka2": "5",
        "operasi": "tambah"
    })

    assert response.status_code == 200
    assert b"999.0" in response.data


def test_pengurangan_web(client):
    response = client.post("/hitung", data={
        "angka1": "10",
        "angka2": "5",
        "operasi": "kurang"
    })

    assert response.status_code == 200
    assert b"5.0" in response.data


def test_perkalian_web(client):
    response = client.post("/hitung", data={
        "angka1": "10",
        "angka2": "5",
        "operasi": "kali"
    })

    assert response.status_code == 200
    assert b"50.0" in response.data


def test_pembagian_web(client):
    response = client.post("/hitung", data={
        "angka1": "10",
        "angka2": "5",
        "operasi": "bagi"
    })

    assert response.status_code == 200
    assert b"2.0" in response.data


def test_pembagian_dengan_nol_web(client):
    response = client.post("/hitung", data={
        "angka1": "10",
        "angka2": "0",
        "operasi": "bagi"
    })

    assert response.status_code == 200
    assert b"Tidak bisa membagi dengan nol" in response.data
