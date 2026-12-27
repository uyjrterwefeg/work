# Set Cover Blitz — Solver Eksak

[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![make.fun](https://img.shields.io/badge/make.fun-Set%20Cover%20Blitz-purple.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Solver eksak untuk bounty gratis [Set Cover Blitz: Minimum Subsets in Least CPU](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499) di make.fun. Untuk setiap instans, program mencari jumlah subset paling sedikit yang menutup semua elemen `{0..U-1}`, atau `-1` bila tidak mungkin.

## Cara kerja

`main.py` (Python 3.13, pustaka standar saja) memakai branch-and-bound atas bitmask:

- subset kosong, duplikat, dan yang termuat di subset lain dibuang;
- batas atas awal dari greedy gain maksimum;
- batas bawah dari packing elemen yang pairwise tidak bisa ditutup satu subset, dan dari gain maksimum;
- cabang pada elemen tak tertutup dengan pilihan subset penutup paling sedikit;
- memo mask tak tertutup yang sudah dikunjungi pada kedalaman lebih kecil.

## Format

Baris pertama `T` (1–64). Setiap instans diawali `U M` (U 1–40, M 1–64), lalu M baris subset: `k` diikuti k indeks elemen. Keluaran satu bilangan per baris, sesuai urutan instans.

Di grader make.fun, program membaca berkas satu-satunya di `/input/<id>.in` dan menulis jawaban ke `/output/<id>.out`. Tanpa berkas itu, program membaca stdin dan menulis ke stdout, jadi contoh publik bisa dicoba langsung:

```text
2
5 4
3 0 1 2
2 2 3
2 3 4
3 0 2 4
4 3
2 0 1
2 1 2
1 0
```

```bash
python3 main.py < sample.txt
# 2
# -1
```

## Lisensi

[MIT](LICENSE)
