from data.koleksi import cari_by_kode
from utils.validasi import input_tidak_kosong, konfirmasi
from utils.tampilan_tabel import cetak_tabel
from data.riwayat import catat_riwayat
from data.undo import rekam_undo
from data.antrean import jumlah_pemesan, bisa_dipinjam_langsung


def ubah_status_buku(buku, status_baru):
    """BAGIAN 1: HANYA mengubah data. Mengganti status buku menjadi status_baru.

    Tidak mencatat riwayat dan tidak merekam undo, jadi aman dipanggil dari
    fitur lain (misalnya Undo) tanpa efek samping.
    """
    buku["status"] = status_baru


def update_status():
    """Mengubah status buku secara otomatis (toggle) setelah konfirmasi."""
    print("=== UPDATE STATUS BUKU ===")
    kode = input_tidak_kosong("Masukkan kode buku")
    buku = cari_by_kode(kode)
    if buku is None:
        print(f"Error: buku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
        return

    print("Data buku:")
    cetak_tabel([buku])

    lama = buku["status"]
    baru = "Dipinjam" if lama == "Tersedia" else "Tersedia"
    aksi = "dipinjam" if baru == "Dipinjam" else "dikembalikan"

    kode_asli = buku["kode_buku"]          # pakai kode dari data, bukan ketikan pengguna
    pemesan = jumlah_pemesan(kode_asli)
    if baru == "Dipinjam" and not bisa_dipinjam_langsung(kode_asli):
        print(f"Error: buku '{buku['judul']}' memiliki {pemesan} pemesan dalam antrean "
              "dan tidak dapat dipinjam langsung. Layani pemesan terlebih dahulu.")
        return
    if baru == "Tersedia" and pemesan > 0:
        print(f"Info: buku '{buku['judul']}' memiliki {pemesan} pemesan dalam antrean. "
              "Setelah dikembalikan, buku dapat diberikan kepada pemesan.")

    if konfirmasi(f"Ubah status dari {lama} menjadi {baru}?"):
        jenis = "PINJAM" if baru == "Dipinjam" else "KEMBALI"
        ubah_status_buku(buku, baru)                                          # BAGIAN 1: ubah data
        catat_riwayat(jenis, buku["kode_buku"], buku["judul"], lama, baru)    # BAGIAN 2: catat riwayat
        rekam_undo(jenis, buku["kode_buku"], data_pulih=lama)   # BAGIAN 3: rekam undo
        print(f"Buku '{buku['judul']}' berhasil {aksi}. "
              f"Status diubah: {lama} menjadi {baru}.")
    else:
        print("Perubahan status dibatalkan.")