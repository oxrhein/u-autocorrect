#!/usr/bin/env python3
"""Funniest Autocorrect Fail — entry writer (stdlib only).

One-liner yang dipilih:

    Sorry I'm late, the elevator broke down and I had to run up twelve
    flights of stairs to get to the mating.

Kenapa baris ini mengikuti pola pemenang one-liner mikro:
  * SATU adegan konkret yang langsung kebayang: karyawan yang telat
    ke rapat karena lift rusak dan harus lari naik dua belas lantai.
    Adegan kantor + angka spesifik ("twelve flights of stairs") bikin
    barisnya punya gambar, bukan lelucon abstrak.
  * Twist ada di kata TERAKHIR: "the mating". Seluruh setup terdengar
    seperti pesan telat yang normal dan sopan, lalu kata terakhir
    membalik semuanya: "meeting" berubah jadi "mating" — satu huruf
    yang hilang, dan pesannya mendadak jadi ajakan kawin ke seluruh
    tim. Kata yang salah jelas, mengejutkan, dan spesifik.
  * Terbaca sebagai slip autocorrect sungguhan, bukan lelucon yang
    ditulis: tidak ada penjelasan ("autocorrect changed..."), tidak
    ada "lol"/"haha", tidak ada meta-komentar. Barisnya BERDIRI
    sebagai pesan yang salah ketik itu sendiri — persis kriteria
    juri: "reads as a real autocorrect slip rather than a written
    joke" dan "the joke is clear without explanation".
  * Orisinal: bukan frasa terkenal, kutipan, atau meme daur ulang
    ("ducking", "orifice", "Satan"). Kombinasi lift rusak + dua
    belas lantai + "the mating" tidak diambil dari mana pun, jadi
    tidak ada risiko duplikat teks dengan entry lain (duplikat =
    didiskualifikasi total).

Gate (dari RULES.txt kit): /output/entry.txt harus teks UTF-8,
1-199 karakter, bukan hanya whitespace. Program ini menulis HANYA ke
$MAKEFUN_OUTPUT_DIR (tidak pernah ke folder repo — grader menjalankan
repo dalam keadaan read-only di /bot), lalu membaca kembali file hasil
dan memverifikasi isinya persis sama dengan yang ditulis.
"""

import os
import sys

LINE = "Sorry I'm late, the elevator broke down and I had to run up twelve flights of stairs to get to the mating."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Gate: 1-199 karakter, bukan hanya whitespace. Batas atas 199
    # (bukan 200) mengikuti RULES.txt: "1 to 199 characters".
    assert 1 <= len(LINE) <= 199, f"line length {len(LINE)} out of range"
    assert LINE.strip(), "line is only whitespace"

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    # Read-back verify: isi file hasil harus persis sama dengan yang ditulis.
    with open(out_path, "r", encoding="utf-8", newline="\n") as f:
        read_back = f.read()
    assert read_back == LINE, "read-back mismatch"
    assert 1 <= len(read_back) <= 199, "read-back length out of range"

    print(f"Wrote {out_path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
