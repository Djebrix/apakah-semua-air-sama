# Apakah semua air sama?

[![make.fun · u-coral-stork-91-apakah-semua-air-sama-09b3382a](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Djebrix/apakah-semua-air-sama/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Djebrix/apakah-semua-air-sama/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)

Entry for the [make.fun bounty "Apakah semua air sama?"](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a).

> Tidak: air keran gratis, air kemasan Rp10 ribu — bedanya cuma label dan orang yang percaya.

## Kenapa baris ini lucu dan tajam

Jawabannya tidak berdebat soal kimia air — ia menyerang dari sisi yang semua orang rasakan: air keran dan air kemasan itu sama-sama air, tapi yang satu gratis dan yang satu dijual sepuluh ribu rupiah. Pukulannya ada di ujung kalimat: yang membedakan bukan airnya, melainkan label dan orang yang percaya pada label itu. Satu kalimat, satu perbandingan harga yang konkret, dan sindiran yang kena ke pembeli sekaligus ke penjualnya.

## Cara kerja

`main.py` (Python 3, stdlib saja) menulis satu baris di atas ke `entry.txt` di dalam `$ENTRY_OUTPUT_DIR` (default `/output`). Barisnya tetap, deterministik, dan panjangnya dijaga 1–140 karakter lewat assert.

```sh
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## File

- `main.py` — program entry, menulis `entry.txt`
- `README.md` — dokumen ini
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet pemilik entry
