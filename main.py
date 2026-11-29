#!/usr/bin/env python3
"""Penyalin deterministik gambar entri news-image.

Gambar final sudah dibuat sebelumnya dan tersimpan sebagai entry.png
di folder yang sama dengan berkas ini. Program ini hanya menyalin
berkas itu ke folder keluaran dengan nama yang sama, byte demi byte,
sehingga hasil salinan selalu identik dengan sumbernya.

Pemakaian:
    python3 main.py [folder-keluaran]

Tanpa argumen, folder keluaran bawaan adalah /output.
"""

import hashlib
import sys
from pathlib import Path

NAMA_BERKAS = "entry.png"
KELUARAN_BAWAAN = "/output"
UKURAN_BLOK = 1024 * 1024


def folder_program():
    """Folder tempat berkas program ini berada."""
    return Path(__file__).resolve().parent


def sidik_jari(lokasi):
    """Sidik SHA-256 dari isi sebuah berkas."""
    pencatat = hashlib.sha256()
    with lokasi.open("rb") as pegangan:
        while True:
            potongan = pegangan.read(UKURAN_BLOK)
            if not potongan:
                break
            pencatat.update(potongan)
    return pencatat.hexdigest()


def salin_terverifikasi(sumber, tujuan):
    """Salin byte demi byte, lalu pastikan hasil sama dengan sumber."""
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    with sumber.open("rb") as masuk, tujuan.open("wb") as keluar:
        while True:
            potongan = masuk.read(UKURAN_BLOK)
            if not potongan:
                break
            keluar.write(potongan)
    if sidik_jari(sumber) != sidik_jari(tujuan):
        raise RuntimeError("hasil salinan tidak identik dengan sumber")


def jalankan(argumen):
    """Titik masuk: tentukan folder keluaran lalu salin gambarnya."""
    if len(argumen) > 2:
        print("pemakaian: python3 main.py [folder-keluaran]", file=sys.stderr)
        return 2
    folder_keluaran = Path(argumen[1]) if len(argumen) == 2 else Path(KELUARAN_BAWAAN)
    sumber = folder_program() / NAMA_BERKAS
    if not sumber.is_file():
        print(f"sumber tidak ditemukan: {sumber}", file=sys.stderr)
        return 1
    tujuan = folder_keluaran / NAMA_BERKAS
    salin_terverifikasi(sumber, tujuan)
    print(f"disalin: {sumber} -> {tujuan}")
    print(f"sha256: {sidik_jari(tujuan)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(jalankan(sys.argv))
