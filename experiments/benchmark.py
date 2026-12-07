
import time
import statistics

from algorithms.gcd import (
    gcd_iteratif,
    gcd_rekursif,
    hitung_gcd_iteratif,
    hitung_gcd_rekursif
)


# ==========================================
# BENCHMARK GCD ITERATIF PADA DATASET
# ==========================================

def benchmark_iteratif(data):
    hasil = []

    start = time.perf_counter()

    for siswa in data:
        gcd = hitung_gcd_iteratif(
            siswa["math"],
            siswa["reading"],
            siswa["writing"]
        )

        hasil.append(gcd)

    end = time.perf_counter()

    waktu = end - start

    return hasil, waktu


# ==========================================
# BENCHMARK GCD REKURSIF PADA DATASET
# ==========================================

def benchmark_rekursif(data):
    hasil = []

    start = time.perf_counter()

    for siswa in data:
        gcd = hitung_gcd_rekursif(
            siswa["math"],
            siswa["reading"],
            siswa["writing"]
        )

        hasil.append(gcd)

    end = time.perf_counter()

    waktu = end - start

    return hasil, waktu


# ==========================================
# MENJALANKAN BENCHMARK DATASET
# ==========================================

def jalankan_benchmark(data):

    hasil_iteratif, waktu_iteratif = benchmark_iteratif(data)

    hasil_rekursif, waktu_rekursif = benchmark_rekursif(data)

    return {
        "jumlah_data": len(data),
        "hasil_iteratif": hasil_iteratif,
        "hasil_rekursif": hasil_rekursif,
        "waktu_iteratif": waktu_iteratif,
        "waktu_rekursif": waktu_rekursif
    }


# ==========================================
# MEMBUAT PASANGAN BILANGAN FIBONACCI
# ==========================================

def buat_pasangan_fibonacci(n):
    """
    Membuat dua bilangan Fibonacci berurutan.

    Pasangan bilangan ini digunakan untuk menguji
    kasus yang membutuhkan banyak langkah
    pada algoritma Euclidean.
    """

    a, b = 0, 1

    for _ in range(n):
        a, b = b, a + b

    return b, a


# ==========================================
# MENGUKUR WAKTU EKSEKUSI GCD
# ==========================================

def ukur_waktu_fungsi(fungsi, a, b, pengulangan):
    """
    Mengukur waktu rata-rata satu pemanggilan GCD.

    Banyak pemanggilan dilakukan dalam satu interval
    agar pengukuran lebih stabil.
    """

    start = time.perf_counter()

    for _ in range(pengulangan):
        hasil = fungsi(a, b)

    end = time.perf_counter()

    waktu_total = end - start

    waktu_rata_rata = waktu_total / pengulangan

    return hasil, waktu_rata_rata


# ==========================================
# BENCHMARK BERDASARKAN UKURAN INPUT
# ==========================================

def benchmark_ukuran_input(
    tingkat_input,
    pengulangan=10000,
    jumlah_sampel=7
):

    hasil_pengujian = []

    for tingkat in tingkat_input:

        # Membuat bilangan Fibonacci
        a, b = buat_pasangan_fibonacci(tingkat)

        waktu_iteratif = []
        waktu_rekursif = []

        hasil_i = None
        hasil_r = None

        # Warm-up: menjalankan fungsi sebelum pengukuran
        gcd_iteratif(a, b)
        gcd_rekursif(a, b)

        # Mengulang pengukuran beberapa sampel
        for sampel in range(jumlah_sampel):

            # Urutan pengukuran dibuat bergantian
            # untuk mengurangi bias urutan eksekusi

            if sampel % 2 == 0:

                hasil_i, waktu_i = ukur_waktu_fungsi(
                    gcd_iteratif,
                    a,
                    b,
                    pengulangan
                )

                hasil_r, waktu_r = ukur_waktu_fungsi(
                    gcd_rekursif,
                    a,
                    b,
                    pengulangan
                )

            else:

                hasil_r, waktu_r = ukur_waktu_fungsi(
                    gcd_rekursif,
                    a,
                    b,
                    pengulangan
                )

                hasil_i, waktu_i = ukur_waktu_fungsi(
                    gcd_iteratif,
                    a,
                    b,
                    pengulangan
                )

            waktu_iteratif.append(waktu_i)
            waktu_rekursif.append(waktu_r)

        # Menyimpan median waktu pengukuran
        hasil_pengujian.append({
            "tingkat_input": tingkat,
            "ukuran_bilangan": len(str(a)),
            "hasil_iteratif": hasil_i,
            "hasil_rekursif": hasil_r,
            "waktu_iteratif": statistics.median(
                waktu_iteratif
            ),
            "waktu_rekursif": statistics.median(
                waktu_rekursif
            )
        })

    return hasil_pengujian
