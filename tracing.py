"""
Tracing fungsi cari_maksimum() dan hitung_median() dari Bagian 01.
Mencetak tabel perubahan nilai variabel langkah demi langkah.
"""


def tracing_cari_maksimum(data):
    print(f"Tracing cari_maksimum({data})")
    print(f"{'Langkah':<8} {'i':<3} {'data[i]':<8} {'data[i] > terbesar?':<21} {'terbesar':<8}")
    print("-" * 52)
    terbesar = data[0]
    print(f"{'awal':<8} {'-':<3} {data[0]:<8} {'(inisialisasi)':<21} {terbesar:<8}")
    for i in range(1, len(data)):
        lebih_besar = data[i] > terbesar
        kondisi = f"{data[i]} > {terbesar} -> {lebih_besar}"
        if lebih_besar:
            terbesar = data[i]
        print(f"{i:<8} {i:<3} {data[i]:<8} {kondisi:<21} {terbesar:<8}")
    print(f"Hasil: {terbesar}\n")
    return terbesar


def tracing_hitung_median(data):
    print(f"Tracing hitung_median({data})")
    urut = sorted(data)
    n = len(urut)
    tengah = n // 2
    print(f"  urut   = {urut}")
    print(f"  n      = {n}")
    print(f"  tengah = n // 2 = {tengah}")
    print(f"  n % 2  = {n % 2} -> {'ganjil' if n % 2 == 1 else 'genap'}")
    if n % 2 == 1:
        hasil = urut[tengah]
        print(f"  hasil  = urut[{tengah}] = {hasil}")
    else:
        hasil = (urut[tengah - 1] + urut[tengah]) / 2
        print(f"  hasil  = (urut[{tengah - 1}] + urut[{tengah}]) / 2 = "
              f"({urut[tengah - 1]} + {urut[tengah]}) / 2 = {hasil}")
    print()
    return hasil


if __name__ == "__main__":
    tracing_cari_maksimum([78, 85, 92, 64, 70, 95])
    tracing_hitung_median([78, 85, 92, 64])
