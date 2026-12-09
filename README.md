# Portofolio UAS Matematika Diskrit

Proyek ini memodelkan hierarki layanan akademik dengan pohon biner dan rute antar-fasilitas menggunakan algoritma Dijkstra.

Proyek UAS Matematika Diskrit, Teknik Informatika, STMIK Antar Bangsa, 2026.

- Penulis: [Rahmad Saputra NIM: 2510076]
- Jalur: A (perorangan)
- Dosen pengampu: [SIGIT WIJANARKO, S.Kom., M.Kom]

## Ringkasan
Skrip W1 membangun pohon biner hierarki layanan akademik sintetis dengan 10 simpul dan menyediakan preorder, inorder, postorder, serta tinggi pohon. Skrip W2 mencari jarak terpendek pada jaringan fasilitas sintetis dengan Dijkstra dan mencetak tabel iterasi. Skrip pilihan P3 menghasilkan tabel kebenaran dan memeriksa kesetaraan proposisi.

## Prasyarat
- Python 3.8 atau lebih baru.
- Tidak ada pustaka tambahan.

## Cara menjalankan
Dari folder utama:

```bash
python src/pohon_biner.py
python src/dijkstra.py
python src/tabel_kebenaran.py
python -m unittest discover -s tests -v
```

## Contoh keluaran
Contoh hasil Dijkstra dari A:
- A: 0
- B: 3 melalui A-C-B
- C: 2 melalui A-C
- D: 8 melalui A-C-B-D
- E: 10 melalui A-C-B-D-E
- F: 13 melalui A-C-B-D-E-F
- G: 14 melalui A-C-B-D-E-F-G
- H: 16 melalui A-C-B-D-E-F-G-H

Bobot dinyatakan dalam satuan puluhan meter. Jalankan program untuk memperoleh tabel iterasi lengkap.

## Struktur repositori
- `src/`: implementasi W1, W2, dan P3.
- `tests/`: pengujian otomatis unittest.
- `data/`: data jaringan sintetis.
- `docs/`: laporan teknis PDF.

## Cara memakai untuk belajar
Mulai dari `pohon_biner.py` untuk memahami simpul, penyisipan, traversal, dan tinggi. Lanjutkan ke `dijkstra.py` untuk melihat pemilihan simpul dengan jarak sementara terkecil. Terakhir, gunakan `tabel_kebenaran.py` untuk memeriksa kombinasi proposisi.

## Keterbatasan dan pengembangan
Model jaringan memakai bobot jarak statis, tidak mempertimbangkan waktu tempuh, kapasitas jalur, kondisi jalan, atau arah satu arah. Pengembangan dapat menambahkan pembacaan JSON langsung, visualisasi graf, dan pembandingan Dijkstra dengan Floyd-Warshall.

## Sitasi, sumber, dan lisensi
Implementasi disusun sebagai bahan latihan berdasarkan konsep pohon biner, graf berbobot, Dijkstra, dan tabel kebenaran pada Pegangan Mahasiswa UAS Matematika Diskrit. Kode menggunakan lisensi MIT; laporan menggunakan CC BY 4.0 sebagai usulan dan perlu disesuaikan dengan kebijakan kampus.

## Pernyataan penggunaan AI
Lihat `PERNYATAAN.md`.
