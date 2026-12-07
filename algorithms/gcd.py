
# ==========================================
# ALGORITMA GCD (EUCLIDEAN ALGORITHM)
# ==========================================

# 1. GCD ITERATIF
def gcd_iteratif(a, b):
    """
    Menghitung GCD menggunakan perulangan while.
    """

    a = abs(a)
    b = abs(b)

    while b != 0:
        sisa = a % b

        a = b
        b = sisa

    return a


# 2. GCD REKURSIF
def gcd_rekursif(a, b):
    """
    Menghitung GCD menggunakan rekursi.
    """

    a = abs(a)
    b = abs(b)

    if b == 0:
        return a

    return gcd_rekursif(b, a % b)


# ==========================================
# GCD DARI TIGA NILAI
# ==========================================

# 3. GCD TIGA NILAI - ITERATIF
def hitung_gcd_iteratif(math, reading, writing):

    hasil = gcd_iteratif(math, reading)

    hasil = gcd_iteratif(hasil, writing)

    return hasil


# 4. GCD TIGA NILAI - REKURSIF
def hitung_gcd_rekursif(math, reading, writing):

    hasil = gcd_rekursif(math, reading)

    hasil = gcd_rekursif(hasil, writing)

    return hasil
