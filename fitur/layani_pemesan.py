"""Fitur Q4 (Layani pemesan / pinjamkan dari antrean) dan Q5 (catat riwayat + kosongkan stack undo)."""

from data.koleksi import cari_by_kode, STATUS_TERSEDIA, STATUS_DIPINJAM
from data.antrean import antrean_buku
from data.riwayat import catat_riwayat
from data.undo import stack_undo
from fitur.status import ubah_status_buku      # fungsi INTI Tahap 3, bukan update_status()
from utils.validasi import input_tidak_kosong
from utils.tampilan_tabel import cetak_tabel


def _nama_pemesan(pemesan):
    """Nama pemesan. Addendum memakai kunci 'nama_pemesan'; 'nama' ikut dibaca
    supaya tetap cocok dengan pemesanan.py (Q3) yang saat ini menyimpan 'nama'."""
    return pemesan.get("nama_pemesan") or pemesan.get("nama") or "-"


def _minta_pilihan():
    """Meminta y / t / n sampai valid. Mengembalikan huruf kecil."""
    while True:
        pilihan = input("Pilihan [y = pinjamkan | t = pemesan tidak jadi | n = kembali]: ").strip().lower()
        if pilihan in ("y", "t", "n"):
            return pilihan
        print("Error: pilih y, t, atau n.")


def _proses_pinjamkan(buku, antrean, pemesan):
    """Pilihan y: keluarkan pemesan, ubah status, catat riwayat, kosongkan stack undo."""
    kode, judul = buku["kode_buku"], buku["judul"]
    nama, no_pesan = _nama_pemesan(pemesan), pemesan["no_pesan"]

    antrean.dequeue()                                                  # pemesan keluar dari antrean
    ubah_status_buku(buku, STATUS_DIPINJAM)                            # fungsi inti: tanpa riwayat & undo
    catat_riwayat("PINJAM_ANTREAN", kode, judul,
                  STATUS_TERSEDIA, STATUS_DIPINJAM)                    # Q5: aksi_dibatalkan otomatis "-"
    stack_undo.clear()                                                 # Q5: antrean berubah -> undo dikosongkan
    # Sengaja TIDAK memanggil rekam_undo(): Q4 bukan aksi yang bisa di-undo.

    print(f"Buku '{judul}' dipinjamkan kepada {nama} (no. pesan {no_pesan}). "
          f"Status diubah: {STATUS_TERSEDIA} menjadi {STATUS_DIPINJAM}.")


def layani_pemesan():
    """Q4: meminjamkan buku kepada pemesan terdepan di antrean buku tersebut."""
    print("=== LAYANI PEMESAN ===")
    kode = input_tidak_kosong("Masukkan kode buku")

    # ---- 1. Validasi (urutan sesuai Addendum), belum menyentuh antrean ----
    buku = cari_by_kode(kode)
    if buku is None:
        print(f"Buku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
        return

    antrean = antrean_buku.get(buku["kode_buku"])   # pakai kode asli dari data, bukan ketikan petugas
    if antrean is None or antrean.is_empty():
        print(f"Tidak ada pemesan untuk buku '{buku['judul']}'.")
        return

    if buku["status"] != STATUS_TERSEDIA:
        print(f"Buku '{buku['judul']}' masih berstatus {buku['status']}. "
              "Pemesan baru bisa dilayani setelah buku dikembalikan.")
        return

    # ---- 2. Lihat (BUKAN keluarkan) pemesan terdepan ----
    pemesan = antrean.front()
    nama = _nama_pemesan(pemesan)
    print("Data buku:")
    cetak_tabel([buku])
    print(f"Pemesan terdepan: no. pesan {pemesan['no_pesan']} - {nama} "
          f"(total antrean: {antrean.size()})")

    # ---- 3. Pilihan petugas, 4. baru ubah antrean ----
    pilihan = _minta_pilihan()

    if pilihan == "y":
        _proses_pinjamkan(buku, antrean, pemesan)
    elif pilihan == "t":
        antrean.dequeue()      # hanya keluar dari antrean: status tetap, tanpa riwayat, undo tidak dikosongkan
        print(f"Pemesan {nama} dikeluarkan dari antrean (tidak jadi).")
    else:                      # "n": tidak ada perubahan apa pun
        print(f"Proses dibatalkan. Pemesan {nama} tetap berada di urutan terdepan.")