"""Fitur Undo (U3) dan Lihat Aksi Terakhir (U5): membatalkan TAMBAH, PINJAM, KEMBALI, dan HAPUS.
Cara kerja: setiap aksi merekam satu entri ke stack_undo (lewat rekam_undo). 
Undo mengambil entri paling atas (aksi terbaru), membalikkan efeknya pada data,
lalu mencatat aksi "UNDO" ke riwayat.
"""
from data.koleksi import cari_by_kode
from data.riwayat import catat_riwayat
from data.undo import stack_undo
from fitur.status import ubah_status_buku
from fitur.hapus_buku import hapus_data_buku, sisip_data_buku


# ----------------------------------------------------------------------
# PESAN. Samakan PERSIS dengan dokumen Bagian 2, Fitur U3 (dicek di uji).
# ----------------------------------------------------------------------
PESAN_STACK_KOSONG = "Tidak ada aksi yang bisa dibatalkan."
PESAN_BUKU_TIDAK_ADA = "Error: buku dengan kode '{kode}' tidak ditemukan, aksi {aksi} tidak bisa dibatalkan."
PESAN_KODE_SUDAH_ADA = "Error: kode '{kode}' sudah dipakai buku lain, aksi {aksi} tidak bisa dibatalkan."
PESAN_BELUM_DIDUKUNG = "Aksi {aksi} belum bisa dibatalkan."
PESAN_BERHASIL = {
    "TAMBAH": "Undo berhasil: penambahan buku '{judul}' dibatalkan.",
    "PINJAM": "Undo berhasil: peminjaman buku '{judul}' dibatalkan. "
              "Status dikembalikan dari {lama} menjadi {baru}.",
    "KEMBALI": "Undo berhasil: pengembalian buku '{judul}' dibatalkan. "
               "Status dikembalikan dari {lama} menjadi {baru}.",
    "HAPUS": "Undo berhasil: buku '{judul}' dikembalikan ke koleksi.",
}

def _ringkasan_buku(buku):
    """Ringkasan buku untuk kolom riwayat, mis. 'Teknologi; 2020'."""
    return f"{buku['genre']}; {buku['tahun_terbit']}"

def _batalkan_tambah(entri, buku):
    """Membatalkan TAMBAH: buku yang tadi ditambahkan dikeluarkan lagi dari koleksi."""
    ringkasan = _ringkasan_buku(buku)
    hapus_data_buku(buku)
    catat_riwayat("UNDO", buku["kode_buku"], buku["judul"],
                  ringkasan, "-", aksi_dibatalkan="TAMBAH")
    return ringkasan, "-"

def _batalkan_status(entri, buku):
    """Membatalkan PINJAM atau KEMBALI: status dikembalikan sesuai data_pulih."""
    status_sebelum_undo = buku["status"]
    status_pulih = entri["data_pulih"]
    ubah_status_buku(buku, status_pulih)
    catat_riwayat("UNDO", buku["kode_buku"], buku["judul"],
                  status_sebelum_undo, status_pulih, aksi_dibatalkan=entri["aksi"])
    return status_sebelum_undo, status_pulih

def _batalkan_hapus(entri, buku):
    """Membatalkan HAPUS: salinan buku disisipkan lagi di posisi (indeks) semula.

    Memakai salinan dict yang tersimpan di entri (data_pulih), bukan dict baru.
    """
    data = entri["data_pulih"]
    sisip_data_buku(entri["posisi"], data)
    ringkasan = _ringkasan_buku(data)
    catat_riwayat("UNDO", data["kode_buku"], data["judul"],
                  "-", ringkasan, aksi_dibatalkan="HAPUS")
    return "-", ringkasan

# Daftar aksi yang bisa di-undo beserta fungsi pembatalnya.
_PEMBATAL = {
    "TAMBAH": _batalkan_tambah,
    "PINJAM": _batalkan_status,
    "KEMBALI": _batalkan_status,
    "HAPUS": _batalkan_hapus,
}


def undo():
    """Membatalkan aksi terakhir. Mengembalikan True jika berhasil, False jika tidak."""
    print("=== UNDO ===")

    entri = stack_undo.pop()                      # ambil DAN buang entri teratas
    if entri is None:
        print(PESAN_STACK_KOSONG)
        return False

    aksi = entri["aksi"]
    pembatal = _PEMBATAL.get(aksi)
    if pembatal is None:                          # aksi belum didukung: jangan hilangkan entrinya
        stack_undo.push(entri)
        print(PESAN_BELUM_DIDUKUNG.format(aksi=aksi))
        return False

    kode = entri["kode_buku"]
    buku = cari_by_kode(kode)
    if aksi == "HAPUS":
        if buku is not None:                      # kode sudah dipakai: tidak boleh ada duplikat
            stack_undo.push(entri)
            print(PESAN_KODE_SUDAH_ADA.format(kode=kode, aksi=aksi))
            return False
        judul = entri["data_pulih"]["judul"]
    else:
        if buku is None:                          # buku sudah tidak ada di koleksi
            stack_undo.push(entri)                # jangan hilangkan entri
            print(PESAN_BUKU_TIDAK_ADA.format(kode=kode, aksi=aksi))
            return False
        judul = buku["judul"]

    lama, baru = pembatal(entri, buku)
    print(PESAN_BERHASIL[aksi].format(judul=judul, lama=lama, baru=baru))
    return True

# ----------------------------------------------------------------------
# U5: Lihat aksi terakhir (hanya membaca, memakai peek)
# ----------------------------------------------------------------------

def _deskripsi_entri(entri):
    """Satu baris penjelasan untuk entri undo, mis. 'PINJAM buku BK001 (status lama: Tersedia)'."""
    aksi, kode = entri["aksi"], entri["kode_buku"]
    if aksi in ("PINJAM", "KEMBALI"):
        return f"{aksi} buku {kode} (status lama: {entri['data_pulih']})"
    if aksi == "HAPUS":
        return f"HAPUS buku {kode} (posisi semula: indeks {entri['posisi']})"
    return f"{aksi} buku {kode}"


def lihat_aksi_terakhir():
    """Menampilkan jumlah aksi yang bisa dibatalkan dan aksi teratas, tanpa mengubah stack."""
    print("=== LIHAT AKSI TERAKHIR ===")

    if stack_undo.is_empty():                     # periksa dulu sebelum peek()
        print(PESAN_STACK_KOSONG)
        return

    print(f"Aksi yang bisa dibatalkan: {stack_undo.size()}")
    print(f"Aksi terakhir: {_deskripsi_entri(stack_undo.peek())}")


    def clear(self):
        """Mengosongkan seluruh isi stack."""
        while not self.is_empty():
            self.pop()