
import pytest

from src.kalkulator import (
    penjumlahan,
    pengurangan,
    perkalian,
    pembagian
)


def test_penjumlahan():
    assert penjumlahan(10, 5) == 15


def test_pengurangan():
    assert pengurangan(10, 5) == 5


def test_perkalian():
    assert perkalian(10, 5) == 50


def test_pembagian():
    assert pembagian(10, 5) == 2


def test_pembagian_dengan_nol():
    with pytest.raises(ValueError):
        pembagian(10, 0)
