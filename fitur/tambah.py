from data.koleksi import koleksi_buku, cari_by_kode
from utils.validasi import input_tidak_kosong, input_tahun
from data.riwayat import catat_riwayat
from data.undo import rekam_undo


def tambah_data_buku(kode, judul, pengarang, genre, tahun):
    """BAGIAN 1: HANYA mengubah data. Membuat buku baru dan memasukkannya ke koleksi.

    Tidak mencatat riwayat dan tidak merekam undo, jadi aman dipanggil dari
    fitur lain (misalnya Undo) tanpa efek samping.
    """
    buku = {
        "kode_buku": kode,
        "judul": judul,
        "pengarang": pengarang,
        "genre": genre,
        "tahun_terbit": tahun,
        "status": "Tersedia",
    }
    koleksi_buku.append(buku)
    return buku


def tambah_buku():
    """Meminta data buku, memvalidasi, lalu menambahkannya ke koleksi."""
    print("=== TAMBAH BUKU BARU ===")

    kode = input_tidak_kosong("Kode buku")
    if cari_by_kode(kode) is not None:
        print(f"Error: kode '{kode}' sudah digunakan. Gunakan kode yang berbeda.")
        return

    judul = input_tidak_kosong("Judul")
    pengarang = input_tidak_kosong("Pengarang")
    genre = input_tidak_kosong("Genre")
    tahun = input_tahun()

    tambah_data_buku(kode, judul, pengarang, genre, tahun)          # BAGIAN 1: ubah data
    catat_riwayat("TAMBAH", kode, judul, None, "Tersedia")          # BAGIAN 2: catat riwayat
    rekam_undo("TAMBAH", kode)                                      # BAGIAN 3: rekam undo
    print(f"Buku '{judul}' dengan kode {kode} berhasil ditambahkan ke koleksi.")