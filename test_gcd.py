
from algorithms.gcd import (
    gcd_iteratif,
    gcd_rekursif,
    hitung_gcd_iteratif,
    hitung_gcd_rekursif
)


# ==========================================
# PENGUJIAN GCD ITERATIF
# ==========================================

def test_gcd_iteratif():
    assert gcd_iteratif(72, 80) == 8
    assert gcd_iteratif(10, 15) == 5
    assert gcd_iteratif(17, 19) == 1
    assert gcd_iteratif(100, 25) == 25
    assert gcd_iteratif(0, 10) == 10

    print("Semua pengujian GCD Iteratif berhasil!")


# ==========================================
# PENGUJIAN GCD REKURSIF
# ==========================================

def test_gcd_rekursif():
    assert gcd_rekursif(72, 80) == 8
    assert gcd_rekursif(10, 15) == 5
    assert gcd_rekursif(17, 19) == 1
    assert gcd_rekursif(100, 25) == 25
    assert gcd_rekursif(0, 10) == 10

    print("Semua pengujian GCD Rekursif berhasil!")


# ==========================================
# PENGUJIAN GCD TIGA NILAI
# ==========================================

def test_gcd_tiga_nilai():
    assert hitung_gcd_iteratif(72, 80, 88) == 8
    assert hitung_gcd_rekursif(72, 80, 88) == 8

    assert hitung_gcd_iteratif(12, 18, 24) == 6
    assert hitung_gcd_rekursif(12, 18, 24) == 6

    print("Semua pengujian GCD tiga nilai berhasil!")


# ==========================================
# MENJALANKAN SELURUH PENGUJIAN
# ==========================================

if __name__ == "__main__":
    test_gcd_iteratif()
    test_gcd_rekursif()
    test_gcd_tiga_nilai()

    print("\nSeluruh pengujian berhasil!")
