"""Fitur Q3: Pesan buku (masuk antrean)."""
from data.koleksi import cari_by_kode
from data.antrean import antrean_buku, Queue, bisa_dipinjam_langsung   # sesuaikan lokasi antrean.py
from data.undo import stack_undo
from utils.validasi import input_tidak_kosong

_no_pesan_terakhir = 0


def pesan_buku():
    """Memasukkan pemesan ke antrean buku yang tidak bisa dipinjam langsung."""
    global _no_pesan_terakhir
    print("=== PESAN BUKU ===")

    kode = input_tidak_kosong("Masukkan kode buku")
    buku = cari_by_kode(kode)
    if buku["status"] == "Tersedia" and bisa_dipinjam_langsung(kode):
        print(f"Buku '{buku['judul']}' tersedia dan tidak ada antrean. "
              "Gunakan menu Update status untuk meminjam.")
        return
    kode = buku["kode_buku"]

    nama = input_tidak_kosong("Nama pemesan")

    if buku["status"] == "Tersedia" and bisa_dipinjam_langsung(kode):
        print(f"Buku '{buku['judul']}' tersedia dan bisa dipinjam langsung, "
              "tidak perlu memesan.")
        return

    if kode not in antrean_buku:
        antrean_buku[kode] = Queue()

    _no_pesan_terakhir += 1
    antrean_buku[kode].enqueue({
        "no_pesan": _no_pesan_terakhir,
        "nama_pemesan": nama,
        "kode_buku": kode,
    })

    stack_undo.clear()

    print(f"Pemesan {nama} masuk antrean buku '{buku['judul']}' "
          f"(no. pesan {_no_pesan_terakhir}, "
          f"posisi {antrean_buku[kode].size()}).")