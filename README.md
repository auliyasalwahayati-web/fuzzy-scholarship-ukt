
# Sistem Seleksi Beasiswa UKT Menggunakan Fuzzy Logic

## Deskripsi Proyek

Proyek ini merupakan sistem pendukung keputusan untuk
menyeleksi penerima beasiswa Uang Kuliah Tunggal (UKT)
menggunakan metode Fuzzy Logic dengan inferensi Mamdani.

Sistem mengevaluasi 50 calon penerima beasiswa berdasarkan
dua atribut, yaitu:

1. Prestasi akademik (IPK).
2. Penghasilan orang tua per bulan.

Berdasarkan kedua atribut tersebut, sistem menghasilkan
skor kelayakan setiap calon penerima beasiswa, kemudian
mengurutkannya dan memilih 10 kandidat terbaik.

## Metode Fuzzy

Sistem menggunakan tahapan Fuzzy Mamdani sebagai berikut:

- Fuzzifikasi: mengubah nilai input menjadi derajat keanggotaan fuzzy.
- Inferensi Mamdani: menerapkan aturan IF–THEN.
- Operator AND: MIN.
- Implikasi: MIN.
- Agregasi: MAX.
- Defuzzifikasi: metode Centroid untuk menghasilkan skor kelayakan.

## Variabel Linguistik

### 1. IPK

Variabel IPK memiliki tiga himpunan linguistik:

- Rendah
- Sedang
- Tinggi

### 2. Penghasilan Orang Tua

Variabel penghasilan orang tua memiliki tiga himpunan
linguistik:

- Rendah
- Sedang
- Tinggi

### 3. Output Kelayakan Beasiswa

Output sistem berupa skor kelayakan dengan lima
himpunan linguistik:

- Sangat Rendah
- Rendah
- Sedang
- Tinggi
- Sangat Tinggi

## Teknologi yang Digunakan

- Python: bahasa pemrograman utama.
- Pandas: membaca dan mengolah data.
- NumPy: perhitungan numerik.
- OpenPyXL: membaca dan menulis file Excel.
- Matplotlib: membuat grafik fungsi keanggotaan.

Proses fuzzifikasi, inferensi, dan defuzzifikasi
diimplementasikan secara mandiri tanpa menggunakan
library Fuzzy Systems siap pakai.

## Struktur Proyek

```text
fuzzy-scholarship-ukt/
├── data/
│   └── beasiswa_ukt.xlsx
├── src/
│   ├── main.py
│   ├── membership.py
│   ├── inference.py
│   ├── defuzzification.py
│   └── ranking.py
├── output/
│   └── peringkat.xlsx
├── docs/
│   └── grafik/
├── README.md
├── requirements.txt
└── .gitignore
```

## Instalasi

Pastikan Python sudah terinstal di komputer.

Instal seluruh library yang dibutuhkan dengan perintah:

```bash
pip install -r requirements.txt
```

## Cara Menjalankan Program

Jalankan program utama melalui terminal pada
direktori project dengan perintah:

```bash
python src/main.py
```

## Output Program

Program menghasilkan:

1. Peringkat 10 calon penerima beasiswa terbaik.
2. File Excel `peringkat.xlsx`.
3. Peringkat seluruh calon penerima beasiswa.
4. Grafik fungsi keanggotaan variabel IPK.
5. Grafik fungsi keanggotaan variabel penghasilan.
6. Grafik fungsi keanggotaan output kelayakan.

Hasil peringkat diurutkan berdasarkan skor kelayakan
tertinggi.

Apabila terdapat skor kelayakan yang sama, prioritas
pemilihan ditentukan berdasarkan:

1. Penghasilan orang tua lebih rendah.
2. IPK lebih tinggi.

## Anggota Kelompok

1. Auliya Salwa Hayati - 108102530004
2. Nur Akhadia Ramadhani  - 108102500033
3. Putri Aliani Susanto - 108102500040
4. Hanifah Hendyana - 108102500031

Program Studi S1 Data Science
Semester Ganjil 2026/2027
