import csv


def baca_dataset(path="dataset/StudentsPerformance.csv"):
    """
    Membaca dataset Students Performance.
    Mengambil nilai matematika, membaca, dan menulis.
    """

    data = []

    with open(path, mode="r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            siswa = {
                "math": int(row["math score"]),
                "reading": int(row["reading score"]),
                "writing": int(row["writing score"])
            }

            data.append(siswa)

    return data