# GCD Algorithm Analyzer

Aplikasi berbasis web untuk menganalisis dan membandingkan performa algoritma Greatest Common Divisor (GCD) menggunakan pendekatan Iteratif dan Rekursif.

Aplikasi ini dikembangkan sebagai bagian dari Tugas Besar Analisis Kompleksitas Algoritma (AKA).

---

## 1. Deskripsi Proyek

Greatest Common Divisor (GCD) merupakan masalah untuk mencari faktor persekutuan terbesar dari dua atau lebih bilangan bulat.

Proyek ini membandingkan dua pendekatan algoritma untuk menyelesaikan permasalahan GCD, yaitu:

- **GCD Iteratif:** Menggunakan perulangan untuk memperoleh nilai GCD.
- **GCD Rekursif:** Menggunakan pemanggilan fungsi secara berulang hingga kondisi dasar terpenuhi.

Kedua pendekatan menggunakan Algoritma Euclidean.

Tujuan proyek ini adalah menganalisis perbedaan waktu eksekusi dan karakteristik kompleksitas dari kedua algoritma.

---

## 2. Tujuan Proyek

1. Mengimplementasikan algoritma GCD Iteratif dan Rekursif.
2. Membandingkan waktu eksekusi kedua algoritma.
3. Menguji algoritma menggunakan dataset Students Performance.
4. Melakukan eksperimen kompleksitas menggunakan bilangan Fibonacci berurutan.
5. Menampilkan hasil pengujian dalam bentuk tabel dan grafik.
6. Menyimpan hasil eksperimen dalam format CSV.

---

## 3. Algoritma yang Digunakan

### A. GCD Iteratif

Algoritma GCD Iteratif menggunakan perulangan `while` untuk menghitung sisa pembagian hingga nilai pembagi menjadi nol.

Kelebihan:
- Tidak membutuhkan pemanggilan fungsi secara berulang.
- Struktur algoritma relatif sederhana.
- Tidak menggunakan stack rekursi.

### B. GCD Rekursif

Algoritma GCD Rekursif menggunakan pemanggilan fungsi terhadap dirinya sendiri dengan menerapkan prinsip Algoritma Euclidean.

Kelebihan:
- Implementasi lebih ringkas.
- Struktur program mengikuti definisi matematis Algoritma Euclidean.

### C. Kompleksitas Algoritma

Kedua algoritma menggunakan Algoritma Euclidean dengan kompleksitas waktu teoritis:

O(log(min(a, b)))

Perbedaan utama keduanya terletak pada cara implementasi, yaitu menggunakan perulangan atau pemanggilan fungsi rekursif.

---

## 4. Dataset

Proyek ini menggunakan dataset Students Performance in Exams.

Dataset berisi data nilai siswa dengan atribut:

- Math Score
- Reading Score
- Writing Score

Ketiga nilai tersebut digunakan sebagai input untuk menghitung GCD setiap siswa.

Dataset memiliki 1.000 baris data siswa.

**Catatan:** Dataset ini digunakan sebagai sumber bilangan untuk pengujian GCD, bukan sebagai data jadwal ujian atau interval waktu.

---

## 5. Metode Pengujian

Proyek ini memiliki dua jenis pengujian.

### A. Benchmark Dataset

Pengujian dilakukan dengan memproses sejumlah data siswa yang dipilih pengguna.

Setiap siswa memiliki tiga nilai yang digunakan untuk menghitung GCD.

Hasil pengujian mencakup:
- Jumlah data yang diproses.
- Waktu eksekusi GCD Iteratif.
- Waktu eksekusi GCD Rekursif.
- Validasi kesamaan hasil kedua algoritma.

### B. Eksperimen Kompleksitas

Pengujian kompleksitas menggunakan pasangan bilangan Fibonacci berurutan.

Pasangan Fibonacci dipilih karena dapat menghasilkan banyak langkah dalam Algoritma Euclidean.

Tingkat input yang tersedia:

10, 20, 30, 40, 50, 60, 70, dan 80.

Pengukuran dilakukan dengan:
- 10.000 pemanggilan fungsi untuk setiap sampel.
- 7 sampel pengukuran.
- Mengambil median waktu rata-rata per pemanggilan.

Hasil pengujian digunakan untuk mengamati perubahan waktu eksekusi ketika ukuran bilangan bertambah.

---

## 6. Fitur Aplikasi

Aplikasi GCD Algorithm Analyzer memiliki fitur:

1. Membaca dataset Students Performance.
2. Memilih algoritma Iteratif, Rekursif, atau Keduanya.
3. Mengatur jumlah data siswa yang diproses.
4. Menampilkan tabel perbandingan waktu eksekusi.
5. Menampilkan grafik perbandingan algoritma.
6. Melakukan validasi kesamaan hasil GCD.
7. Melakukan eksperimen kompleksitas.
8. Menampilkan grafik kompleksitas algoritma.
9. Menyimpan hasil benchmark ke file CSV.

---

## 7. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Framework aplikasi web |
| Pandas | Pengolahan data dan tabel |
| Matplotlib | Visualisasi grafik |
| CSV | Penyimpanan dataset dan hasil pengujian |

---

## 8. Struktur Folder

```text
AKA-GCD/
│
├── app.py
├── test_gcd.py
├── requirements.txt
├── README.md
│
├── algorithms/
│   ├── __init__.py
│   └── gcd.py
│
├── data/
│   ├── __init__.py
│   └── dataset.py
│
├── dataset/
│   └── StudentsPerformance.csv
│
├── experiments/
│   ├── __init__.py
│   └── benchmark.py
│
├── utils/
│   ├── __init__.py
│   └── helpers.py
│
└── results/
    ├── hasil_benchmark_dataset.csv
    └── hasil_eksperimen_kompleksitas.csv
```

---

## 9. Cara Menjalankan Aplikasi

### A. Persiapan

Pastikan Python sudah terinstal di komputer.

Clone atau buka folder proyek AKA-GCD.

### B. Instalasi Library

Jalankan perintah berikut pada terminal:

```bash
pip install -r requirements.txt
```

### C. Menjalankan Aplikasi

Jalankan perintah:

```bash
streamlit run app.py
```

Aplikasi akan terbuka melalui browser.

---

## 10. Output Pengujian

Aplikasi menghasilkan dua file utama:

**1. hasil_benchmark_dataset.csv**

Berisi hasil perbandingan waktu eksekusi algoritma berdasarkan jumlah data siswa.

**2. hasil_eksperimen_kompleksitas.csv**

Berisi hasil eksperimen berdasarkan tingkat input Fibonacci, ukuran bilangan, hasil GCD, dan waktu eksekusi kedua algoritma.

---

## 11. Kesimpulan

Proyek ini mengimplementasikan dan membandingkan algoritma GCD Iteratif dan Rekursif menggunakan Algoritma Euclidean.

Pengujian dilakukan melalui dataset Students Performance dan eksperimen bilangan Fibonacci berurutan.

Kedua algoritma memiliki kompleksitas waktu teoritis O(log(min(a, b))). Namun, waktu eksekusi aktual dapat berbeda karena karakteristik implementasi dan overhead pemanggilan fungsi.

Hasil eksperimen digunakan untuk mengamati serta menganalisis perbedaan performa kedua pendekatan.

---

## 12. Pengembang

**Proyek:** GCD Algorithm Analyzer

**Mata Kuliah:** Analisis Kompleksitas Algoritma (AKA)

**Institusi:** Telkom University
