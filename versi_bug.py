"""
Versi LAMA (mengandung bug) dari fungsi statistik Bagian 01.
Disimpan hanya sebagai bukti proses debugging. Jangan dipakai.
"""


def hitung_median_bug(data):
    # BUG 1: data tidak diurutkan terlebih dahulu.
    # BUG 2: untuk banyak data genap, hanya mengambil satu elemen tengah.
    n = len(data)
    tengah = n // 2
    return data[tengah]


def hitung_rata_rata_bug(data):
    # BUG 3: tidak memeriksa list kosong -> ZeroDivisionError.
    total = 0
    for nilai in data:
        total = total + nilai
    return total / len(data)


if __name__ == "__main__":
    contoh = [78, 85, 92, 64]
    print("Data          :", contoh)
    print("Median (bug)  :", hitung_median_bug(contoh), " <- seharusnya 81.5")
    try:
        hitung_rata_rata_bug([])
    except ZeroDivisionError as e:
        print("Rata-rata([]) : program berhenti dengan ZeroDivisionError:", e)
