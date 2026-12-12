"""Fitur 6 Hapus buku dari koleksi."""
from data.koleksi import koleksi_buku, cari_by_kode
from utils.validasi import input_tidak_kosong, konfirmasi
from utils.tampilan_tabel import cetak_tabel
from data.riwayat import catat_riwayat
from data.undo import rekam_undo
from data.antrean import jumlah_pemesan

def hapus_data_buku(buku):
    """BAGIAN 1: HANYA mengubah data. Mengeluarkan buku dari koleksi."""
    koleksi_buku.remove(buku)


def sisip_data_buku(posisi, data_buku):
    """HANYA mengubah data. Menyisipkan data_buku tepat di indeks posisi."""
    koleksi_buku.insert(posisi, data_buku)

def hapus_buku():
    """Menghapus buku setelah konfirmasi. Buku berstatus Dipinjam tidak boleh dihapus."""
    print("=== HAPUS BUKU ===")
    kode = input_tidak_kosong("Masukkan kode buku")
    buku = cari_by_kode(kode)
    if buku is None:
        print(f"Buku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
        return

    print("Data buku:")
    cetak_tabel([buku])

    if buku["status"] == "Dipinjam":
        print(f"Error: buku '{buku['judul']}' sedang dipinjam dan tidak dapat dihapus. "
              "Kembalikan buku terlebih dahulu.")
        return

    pemesan = jumlah_pemesan(buku["kode_buku"])
    if pemesan > 0:
        print(f"Error: buku '{buku['judul']}' masih memiliki {pemesan} pemesan dalam antrean "
              "dan tidak dapat dihapus. Layani atau selesaikan antrean terlebih dahulu.")
        return

    if konfirmasi("Yakin ingin menghapus buku ini?"):
        posisi = koleksi_buku.index(buku)      # catat indeks SEBELUM dihapus
        salinan = buku.copy()                  # salinan dict, bukan referensi
        hapus_data_buku(buku)                                                      # BAGIAN 1: ubah data
        catat_riwayat("HAPUS", buku["kode_buku"], buku["judul"],
                      buku["status"], None)                                        # BAGIAN 2: catat riwayat
        rekam_undo("HAPUS", buku["kode_buku"], data_pulih=salinan, posisi=posisi)  # BAGIAN 3: rekam undo
        print(f"Buku '{buku['judul']}' dengan kode {buku['kode_buku']} "
          "berhasil dihapus dari koleksi.")
    
    else:
        print("Penghapusan dibatalkan.")