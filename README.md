# Bagian 05 — Debugging, Tracing, Testing, dan Test Case

Program yang diuji: **Bagian 01 – Pengolah Nilai Ulangan** ([`../bagian01_list/nilai_ulangan.py`](../bagian01_list/nilai_ulangan.py)), khususnya fungsi-fungsi statistiknya:
`hitung_jumlah`, `hitung_rata_rata`, `cari_maksimum`, `cari_minimum`, `hitung_median`, `hitung_tuntas`.

| File | Keterangan |
|---|---|
| [`test_statistik.py`](test_statistik.py) | Pengujian otomatis dengan `unittest` (13 test case) |
| [`tracing.py`](tracing.py) | Mencetak tabel tracing variabel langkah demi langkah |
| [`versi_bug.py`](versi_bug.py) | Kode **sebelum** diperbaiki (mengandung bug), sebagai bukti debugging |

Cara menjalankan:
```bash
cd bagian05_testing
python test_statistik.py   # testing
python tracing.py          # tracing
python versi_bug.py        # memperlihatkan bug pada versi lama
```

---

## 1. Testing — Tabel Test Case

Data kelas yang dipakai: `DATA_KELAS = [78, 85, 92, 64, 70, 88, 95, 73, 81, 67]`

| No | Jenis | Fungsi | Masukan | Keluaran yang Diharapkan | Keluaran Sebenarnya | Status |
|---|---|---|---|---|---|---|
| TC01 | Normal | `hitung_jumlah` | `DATA_KELAS` | `793` | `793` | ✅ Lulus |
| TC02 | Normal | `hitung_rata_rata` | `DATA_KELAS` | `79.3` | `79.3` | ✅ Lulus |
| TC03 | Normal | `cari_maksimum` / `cari_minimum` | `DATA_KELAS` | `95` / `64` | `95` / `64` | ✅ Lulus |
| TC04 | Normal | `hitung_median` (n genap) | `DATA_KELAS` | `(78+81)/2 = 79.5` | `79.5` | ✅ Lulus |
| TC05 | Normal | `hitung_median` (n ganjil) | `[90, 60, 75]` | `75` | `75` | ✅ Lulus |
| TC06 | Batas | rata-rata, median, maks | `[88]` (satu data) | `88`, `88`, `88` | `88`, `88`, `88` | ✅ Lulus |
| TC07 | Batas | `cari_minimum` / `cari_maksimum` | `[0, 100, 50]` | `0` / `100` | `0` / `100` | ✅ Lulus |
| TC08 | Batas | `hitung_tuntas` | `[75, 74.9, 100]` | `2` (75 tepat KKM dihitung tuntas) | `2` | ✅ Lulus |
| TC09 | Batas | `hitung_median` | `[80, 80, 80, 80]` | `80` | `80` | ✅ Lulus |
| TC10 | Batas | `hitung_rata_rata`, `hitung_median` | `[]` (list kosong) | `ValueError` dengan pesan jelas | `ValueError("Data kosong, ...")` | ✅ Lulus |
| TC11 | Tidak valid | `hitung_jumlah` | `[80, "90", 70]` | `ValueError` | `ValueError("Data ke-2 ('90') bukan angka.")` | ✅ Lulus |
| TC12 | Tidak valid | `cari_maksimum` | `[80, None, 70]` | `ValueError` | `ValueError("Data ke-2 (None) bukan angka.")` | ✅ Lulus |
| TC13 | Efek samping | `hitung_median` | `[92, 64, 78]` | list asli tetap `[92, 64, 78]` | `[92, 64, 78]` | ✅ Lulus |

**Hasil menjalankan `python test_statistik.py`:**
```
test_TC01_jumlah_normal ... ok
test_TC02_rata_rata_normal ... ok
test_TC03_maks_min_normal ... ok
test_TC04_median_genap ... ok
test_TC05_median_ganjil ... ok
test_TC06_satu_data ... ok
test_TC07_nilai_ekstrem_0_dan_100 ... ok
test_TC08_nilai_tepat_kkm ... ok
test_TC09_semua_nilai_sama ... ok
test_TC10_list_kosong ... ok
test_TC11_data_berisi_teks ... ok
test_TC12_data_berisi_none ... ok
test_TC13_list_asli_tidak_berubah ... ok

----------------------------------------------------------------------
Ran 13 tests in 0.005s

OK
```

### Hasil pengujian pada versi SEBELUM diperbaiki
Test case yang sama dijalankan pada kode lama (lihat bagian 3). Hasilnya:

| No | Masukan | Diharapkan | Sebenarnya (versi bug) | Status |
|---|---|---|---|---|
| TC04 | `DATA_KELAS` | `79.5` | `88` (elemen indeks 5 dari data yang **belum diurutkan**) | ❌ Gagal |
| TC05 | `[90, 60, 75]` | `75` | `60` | ❌ Gagal |
| TC10 | `[]` | `ValueError` dengan pesan jelas | `ZeroDivisionError: division by zero` (program berhenti) | ❌ Gagal |
| TC11 | `[80, "90", 70]` | `ValueError` | `TypeError: unsupported operand type(s) for +: 'int' and 'str'` | ❌ Gagal |

Kegagalan inilah yang mengarahkan proses debugging.

---

## 2. Tracing — Tabel Perubahan Nilai Variabel

### 2a. Tracing `cari_maksimum([78, 85, 92, 64, 70, 95])`

Potongan kode yang ditelusuri:
```python
terbesar = data[0]
for i in range(1, len(data)):
    if data[i] > terbesar:
        terbesar = data[i]
return terbesar
```

| Langkah | `i` | `data[i]` | Kondisi `data[i] > terbesar` | `terbesar` |
|---|---|---|---|---|
| awal | – | 78 | (inisialisasi `terbesar = data[0]`) | **78** |
| 1 | 1 | 85 | 85 > 78 → **True** | **85** |
| 2 | 2 | 92 | 92 > 85 → **True** | **92** |
| 3 | 3 | 64 | 64 > 92 → False | 92 |
| 4 | 4 | 70 | 70 > 92 → False | 92 |
| 5 | 5 | 95 | 95 > 92 → **True** | **95** |
| selesai | – | – | perulangan berakhir | **hasil = 95** |

Nilai `terbesar` hanya berubah ketika ditemukan elemen yang lebih besar. Hasil akhir 95 sesuai dengan nilai maksimum yang sebenarnya.

### 2b. Tracing `hitung_median([78, 85, 92, 64])` (banyak data genap)

```python
urut = sorted(data)
n = len(urut)
tengah = n // 2
if n % 2 == 1:
    return urut[tengah]
return (urut[tengah - 1] + urut[tengah]) / 2
```

| Langkah | Pernyataan | `urut` | `n` | `tengah` | `n % 2` | Hasil |
|---|---|---|---|---|---|---|
| 1 | `urut = sorted(data)` | `[64, 78, 85, 92]` | – | – | – | – |
| 2 | `n = len(urut)` | `[64, 78, 85, 92]` | 4 | – | – | – |
| 3 | `tengah = n // 2` | `[64, 78, 85, 92]` | 4 | 2 | – | – |
| 4 | `if n % 2 == 1` | `[64, 78, 85, 92]` | 4 | 2 | 0 → False (genap) | – |
| 5 | `(urut[1] + urut[2]) / 2` | `[64, 78, 85, 92]` | 4 | 2 | 0 | (78 + 85) / 2 = **81.5** |

**Keluaran `python tracing.py`:**
```
Tracing cari_maksimum([78, 85, 92, 64, 70, 95])
Langkah  i   data[i]  data[i] > terbesar?   terbesar
----------------------------------------------------
awal     -   78       (inisialisasi)        78
1        1   85       85 > 78 -> True       85
2        2   92       92 > 85 -> True       92
3        3   64       64 > 92 -> False      92
4        4   70       70 > 92 -> False      92
5        5   95       95 > 92 -> True       95
Hasil: 95

Tracing hitung_median([78, 85, 92, 64])
  urut   = [64, 78, 85, 92]
  n      = 4
  tengah = n // 2 = 2
  n % 2  = 0 -> genap
  hasil  = (urut[1] + urut[2]) / 2 = (78 + 85) / 2 = 81.5
```

---

## 3. Debugging — Bug yang Ditemukan dan Perbaikannya

### Bug 1: Median salah (data tidak diurutkan & kasus genap diabaikan)

**Gejala:** untuk data `[78, 85, 92, 64]` program menampilkan median **92**, padahal seharusnya **81,5**. TC04 dan TC05 gagal.

**Kode sebelum diperbaiki** ([`versi_bug.py`](versi_bug.py)):
```python
def hitung_median_bug(data):
    n = len(data)
    tengah = n // 2
    return data[tengah]
```

**Penyebab** (ditemukan lewat tracing):

| Langkah | `data` | `n` | `tengah` | Hasil |
|---|---|---|---|---|
| 1 | `[78, 85, 92, 64]` (belum urut!) | 4 | – | – |
| 2 | `[78, 85, 92, 64]` | 4 | 2 | – |
| 3 | `return data[2]` | 4 | 2 | **92** ❌ |

1. Data **tidak diurutkan** dulu, sehingga `data[tengah]` hanyalah elemen di posisi tengah list, bukan nilai tengah.
2. Untuk banyak data **genap** ada dua nilai tengah, tetapi kode hanya mengambil satu.

**Kode sesudah diperbaiki** ([`nilai_ulangan.py`](../bagian01_list/nilai_ulangan.py)):
```python
def hitung_median(data):
    if len(data) == 0:
        raise ValueError("Data kosong, median tidak dapat dihitung.")
    validasi_data(data)
    urut = sorted(data)          # 1) urutkan dulu (salinan, list asli tidak berubah)
    n = len(urut)
    tengah = n // 2
    if n % 2 == 1:               # 2) n ganjil -> satu nilai tengah
        return urut[tengah]
    return (urut[tengah - 1] + urut[tengah]) / 2   # n genap -> rata-rata dua nilai tengah
```
Dipakai `sorted()` (bukan `data.sort()`) agar urutan list asli milik pemanggil tidak ikut berubah — hal ini dibuktikan oleh TC13.

### Bug 2: Program berhenti tiba-tiba ketika list kosong

**Gejala:** `hitung_rata_rata_bug([])` menyebabkan `ZeroDivisionError: division by zero` dan program berhenti (TC10 gagal).

**Kode sebelum diperbaiki:**
```python
def hitung_rata_rata_bug(data):
    total = 0
    for nilai in data:
        total = total + nilai
    return total / len(data)      # len([]) = 0 -> pembagian dengan nol
```

**Penyebab:** tidak ada pemeriksaan kasus batas "data kosong", sehingga terjadi pembagian dengan nol.

**Kode sesudah diperbaiki:**
```python
def hitung_rata_rata(data):
    if len(data) == 0:
        raise ValueError("Data kosong, rata-rata tidak dapat dihitung.")
    return hitung_jumlah(data) / len(data)
```
Sekarang kesalahan dilaporkan dengan pesan yang jelas, dan fungsi `hitung_jumlah` juga memanggil `validasi_data()` sehingga data berisi teks atau `None` menghasilkan `ValueError` yang mudah dipahami (TC11, TC12), bukan `TypeError` yang membingungkan.

**Bukti — keluaran `python versi_bug.py`:**
```
Data          : [78, 85, 92, 64]
Median (bug)  : 92  <- seharusnya 81.5
Rata-rata([]) : program berhenti dengan ZeroDivisionError: division by zero
```

---

## 4. Kesimpulan
- **Testing** dengan 13 test case (5 normal, 5 batas, 2 tidak valid, 1 efek samping) menunjukkan seluruh fungsi statistik versi akhir **lulus semua**.
- **Tracing** membantu melihat bahwa versi lama mengambil elemen tengah dari list yang belum diurutkan.
- **Debugging** memperbaiki 2 bug: median (urutkan + tangani n genap) dan pembagian dengan nol pada list kosong.
