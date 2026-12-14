"""Sistem Perpustakaan Mini (Tahap 1: Array & Struct).

Jalankan dengan: python main.py
"""
from fitur.tambah import tambah_buku
from fitur.tampil import tampil_semua_buku
from fitur.cari import cari_buku
from fitur.status import update_status
from fitur.filter_genre import filter_genre
from fitur.hapus_buku import hapus_buku
from fitur.riwayat import tampil_riwayat, tampil_riwayat_per_kode, tampil_riwayat_terbaru
from fitur.undo import undo, lihat_aksi_terakhir
from fitur.pemesanan import pesan_buku
from fitur.layani_pemesan import layani_pemesan
from fitur.lihat_antrean import lihat_antrean
from utils.validasi import bersihkan_layar

MENU = {
    "1": ("Tambah buku baru", tambah_buku),
    "2": ("Tampilkan semua buku", tampil_semua_buku),
    "3": ("Cari buku", cari_buku),
    "4": ("Update status buku", update_status),
    "5": ("Filter buku berdasarkan genre", filter_genre),
    "6": ("Hapus buku", hapus_buku),
    "7": ("Tampilkan riwayat", tampil_riwayat),
    "8": ("Riwayat per kode buku", tampil_riwayat_per_kode),
    "9": ("Riwayat terbaru ", tampil_riwayat_terbaru),   
    "10": ("Undo aksi terakhir", undo),
    "11": ("Lihat aksi terakhir", lihat_aksi_terakhir),
    "12": ("Pesan buku (masuk antrean)", pesan_buku),
    "13": ("Layani pemesan", layani_pemesan),
    "14": ("Lihat antrean pemesanan", lihat_antrean),
}

def tampilkan_menu():
    print("\n=== SISTEM PERPUSTAKAAN MINI ===")
    for nomor, (nama, _) in MENU.items():
        print(f"{nomor}. {nama}")
    print("0. Keluar")


def main():
    while True:
        bersihkan_layar() 
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih. Program selesai.")
            break
        if pilihan in MENU:
            print()
            MENU[pilihan][1]()
        else:
            print(f"Pilihan tidak valid. Masukkan angka 0 sampai {len(MENU)}.")
        input("\nTekan Enter untuk kembali ke menu...")


if __name__ == "__main__":
    main()
