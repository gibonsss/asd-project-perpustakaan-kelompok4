"""Fungsi tampilan yang dipakai bersama (F2, F3 judul, F5)."""


def _potong(teks, panjang):
    """Memotong teks yang melebihi lebar kolom agar tabel tetap rapi."""
    if teks is None:          
        return "-"
    teks = str(teks)
    if len(teks) > panjang:
        return teks[:panjang - 3] + "..."
    return teks


def cetak_tabel(daftar_buku):
    """Mencetak tabel dari list buku (list of dict)."""
    garis = "-" * 100
    print(garis)
    print(f"{'No':<4}{'Kode':<9}{'Judul':<28}{'Pengarang':<20}"
          f"{'Genre':<16}{'Tahun':<7}Status")
    print(garis)
    for no, b in enumerate(daftar_buku, start=1):
        status = f"[{b['status'].upper()}]"
        print(f"{no:<4}{_potong(b['kode_buku'], 8):<9}"
              f"{_potong(b['judul'], 27):<28}"
              f"{_potong(b['pengarang'], 19):<20}"
              f"{_potong(b['genre'], 15):<16}"
              f"{b['tahun_terbit']:<7}{status}")
    print(garis)

def cetak_tabel_riwayat(riwayat_linked_list):
    """Mencetak tabel riwayat dengan garis pemisah antar kolom."""
    judul_kolom = ["No", "Waktu", "Aksi", "Kode", "Judul Buku", "Lama", "Baru"]
    lebar = [4, 19, 8, 8, 22, 10, 10]   # lebar isi tiap kolom

    def baris(isi):
        """Menyusun satu baris: setiap sel dipotong, diratakan kiri, dipisah '|'."""
        sel = [f"{_potong(t, w):<{w}}" for t, w in zip(isi, lebar)]
        return "| " + " | ".join(sel) + " |"

    # Garis pemisah horizontal, contoh: +------+-------------------+----...+
    garis = "+" + "+".join("-" * (w + 2) for w in lebar) + "+"

    print(garis)
    print(baris(judul_kolom))
    print(garis)

    ringkasan = {"TAMBAH": 0, "PINJAM": 0, "KEMBALI": 0, "HAPUS": 0, "UNDO": 0}
    no_tampil = 1
    current = riwayat_linked_list.tail
    while current is not None:
        r = current.data
        print(baris([no_tampil, r["waktu"], r["aksi"], r["kode_buku"],
                     r["judul"], r["nilai_lama"], r["nilai_baru"]]))
        if r["aksi"] in ringkasan:
            ringkasan[r["aksi"]] += 1
        no_tampil += 1
        current = current.prev
    print(garis)

    total = sum(ringkasan.values())
    print(f"Ringkasan: TAMBAH {ringkasan['TAMBAH']} | "
      f"PINJAM {ringkasan['PINJAM']} | "
      f"KEMBALI {ringkasan['KEMBALI']} | "
      f"HAPUS {ringkasan['HAPUS']} | "
      f"UNDO {ringkasan['UNDO']} | Total {total}")   # ← tambahan "UNDO {...} |"
    
def cetak_tabel_riwayat_terbaru(riwayat_linked_list, n):
    """Mencetak n riwayat PALING BARU (terbaru di baris paling atas).

    Berbeda dari cetak_tabel_riwayat() yang jalan maju dari head,
    fungsi ini jalan MUNDUR mulai dari tail lewat node.prev, dan
    berhenti setelah n baris atau setelah mencapai head.
    """
    judul_kolom = ["No", "Waktu", "Aksi", "Kode", "Judul Buku", "Lama", "Baru"]
    lebar = [4, 19, 8, 8, 22, 10, 10]

    def baris(isi):
        sel = [f"{_potong(t, w):<{w}}" for t, w in zip(isi, lebar)]
        return "| " + " | ".join(sel) + " |"

    garis = "+" + "+".join("-" * (w + 2) for w in lebar) + "+"

    print(garis)
    print(baris(judul_kolom))
    print(garis)

    ringkasan = {"TAMBAH": 0, "PINJAM": 0, "KEMBALI": 0, "HAPUS": 0, "UNDO": 0}
    ditampilkan = 0
    current = riwayat_linked_list.tail       # mulai dari BELAKANG
    while current is not None and ditampilkan < n:
        r = current.data
        no_tampil = ditampilkan + 1
        print(baris([no_tampil, r["waktu"], r["aksi"], r["kode_buku"],
                     r["judul"], r["nilai_lama"], r["nilai_baru"]]))
        if r["aksi"] in ringkasan:
            ringkasan[r["aksi"]] += 1
        ditampilkan += 1
        current = current.prev                # jalan MUNDUR
    print(garis)

    print(f"Menampilkan {ditampilkan} riwayat terbaru dari total "
          f"{riwayat_linked_list.panjang()} riwayat.")
    print(f"Ringkasan: TAMBAH {ringkasan['TAMBAH']} | "
      f"PINJAM {ringkasan['PINJAM']} | "
      f"KEMBALI {ringkasan['KEMBALI']} | "
      f"HAPUS {ringkasan['HAPUS']} | "
      f"UNDO {ringkasan['UNDO']} | Total {ditampilkan}")