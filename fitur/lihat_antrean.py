"""Fitur Q6: Lihat antrean pemesanan.
Hanya MEMBACA antrean (tidak mengubah data, tidak mencatat riwayat/undo)."""
from data.koleksi import cari_by_kode
from data.antrean import antrean_buku

PESAN_ANTREAN_KOSONG = "Belum ada antrean pemesanan."


def _antrean_berisi():
    berisi = [(kode, antrean) for kode, antrean in antrean_buku.items()
              if not antrean.is_empty()]
    berisi.sort(key=lambda item: item[1].front()["no_pesan"])
    return berisi


def lihat_antrean():
    print("=== LIHAT ANTREAN PEMESANAN ===")
    berisi = _antrean_berisi()
    if not berisi:
        print(PESAN_ANTREAN_KOSONG)
        return
    garis = "-" * 44
    for kode, antrean in berisi:
        buku = cari_by_kode(kode)
        judul = buku["judul"] if buku else "(buku tidak ditemukan)"
        status = buku["status"] if buku else "-"
        print(f"\nBuku: '{judul}' ({kode}, status {status}, menunggu {antrean.size()})")
        print(garis)
        print(f"{'Posisi':<8}{'No. Pesan':<11}Nama Pemesan")
        print(garis)
        for posisi, pemesan in enumerate(antrean.to_list(), start=1):
            print(f"{posisi:<8}{pemesan['no_pesan']:<11}{pemesan['nama_pemesan']}")
        print(garis)
        print(f"Berikutnya: {antrean.front()['nama_pemesan']}.")