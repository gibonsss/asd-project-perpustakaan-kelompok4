# asd-project-perpustakaan-kelompok4
UTS ALGORITMA DAN STRUKTUR DATA

# Sistem Perpustakaan Mini

**Kelompok 4** | Algoritma dan Struktur Data | Sistem Informasi, FTI Unmer Malang

## Anggota Kelompok

| Nama | NIM | Username GitHub |
|---|---|---|
| Fathir Wafi Ivansyah | 25083000004 | DeJ4v9 |
| Giftfen Yurian Adventius | 25083000008 | gifen45-spec |
| Azizah Nailah Ramadhani | 25083000013 | nailahazizah07 |
| Ahmad Yusuf Mahendra | 25083000049 | YuuQwarl |
| Ghibran Maulana Surya | 25083000050 | gibonsss |

## Deskripsi Sistem

Sistem Perpustakaan Mini adalah program berbasis terminal (CLI) untuk membantu petugas mengelola koleksi buku: menambah, menampilkan, mencari, memfilter berdasarkan genre, mengubah status peminjaman, dan menghapus buku. Setiap buku disimpan sebagai dictionary dalam list of dictionary di memori (Array of Struct). Data tidak disimpan ke file, sehingga kembali ke data contoh setiap program dijalankan ulang

## Cara Menjalankan

Syarat: Python 3.8 atau lebih baru. Tidak memerlukan library tambahan.

```bash
git clone https://github.com/(gibonsss)/asd-project-perpustakaan-kelompok4.git
cd asd-project-perpustakaan-kelompok4
python main.py
```

Program menampilkan menu utama. Ketik angka menu (0 sampai 11), lalu tekan Enter.
Setelah sebuah fitur selesai, tekan Enter lagi untuk kembali ke menu.

## Fitur yang Sudah Ada (Tahap 1)

- [x] **F1 Tambah Buku Baru**: validasi kode duplikat, field kosong, dan tahun terbit; status awal otomatis Tersedia
- [x] **F2 Tampilkan Semua Buku**: tabel koleksi dengan ringkasan total, Tersedia, dan Dipinjam
- [x] **F3 Cari Buku**: berdasarkan kode (exact match) atau judul (partial match, tidak case sensitive)
- [x] **F4 Update Status Buku**: status berganti otomatis antara Tersedia dan Dipinjam setelah konfirmasi (y/n)
- [x] **F5 Filter Buku Berdasarkan Genre**: partial match, tidak case sensitive
- [x] **F6 Hapus Buku**: buku berstatus Dipinjam tidak dapat dihapus; penghapusan memerlukan konfirmasi (y/n)

## Fitur Tahap 2 (Riwayat)

Setiap tambah, pinjam, kembali, hapus, dan undo dicatat di riwayat (Doubly Linked List buatan sendiri).

- [x] **Menu 7 Tampilkan riwayat**: tabel seluruh riwayat dengan ringkasan per aksi (termasuk hitungan UNDO)
- [x] **Menu 8 Riwayat per kode buku**
- [x] **Menu 9 Riwayat terbaru (N)**: ditelusuri mundur dari tail

### Pembagian Tugas Tahap 2 (Riwayat)

| Anggota | Tugas |
|---|---|
| Ahmad Yusuf Mahendra | Fondasi Singly Linked List di `data/riwayat.py` (Node, RiwayatLinkedList, catat_riwayat) |
| Azizah Nailah Ramadhani | Hook pencatatan otomatis di `tambah.py`, `status.py`, `hapus_buku.py` |
| Giftfen Yurian Adventius | Menu 7: tampilkan semua riwayat, fungsi `cetak_tabel_riwayat()` |
| Fathir Wafi Ivansyah | Menu 8: riwayat per kode buku |
| Ghibran Maulana Surya | Upgrade ke Doubly Linked List, Menu 9: riwayat terbaru, testing, merge |

## Fitur Tahap 3 (Undo dengan Stack)

- [x] **U1 Modul Stack Undo**: class `Stack` buatan sendiri di `data/undo.py` (push, pop, peek, is_empty, size); pop dan peek aman saat stack kosong
- [x] **U2 Rekam Aksi Otomatis**: F1, F4, dan F6 memanggil satu fungsi `rekam_undo()`, hanya jika aksi berhasil (setelah konfirmasi y)
- [x] **U3 Undo Aksi Terakhir (menu 10)**: membatalkan TAMBAH, PINJAM, KEMBALI, dan HAPUS (buku kembali di posisi semula); Undo memakai fungsi inti yang hanya mengubah data, jadi tidak menambah entri baru ke stack
- [x] **U4 Catat Undo ke Riwayat**: catatan `UNDO (aksi)` dengan field `aksi_dibatalkan`, tampil di menu 7, 8, dan 9
- [x] **U5 Lihat Aksi Terakhir (menu 11)**: jumlah aksi dan aksi teratas memakai `peek()`, tanpa mengubah stack


## Data Contoh

Program dimulai dengan 6 buku contoh (BK001 sampai BK006), tiga di antaranya
berstatus Dipinjam, sehingga seluruh fitur dapat langsung dicoba.

koleksi_buku = [
    _buku("BK001", "Algoritma dan Pemrograman", "Rinaldi Munir",     "Teknologi",    2020, STATUS_TERSEDIA),
    _buku("BK002", "Laskar Pelangi",            "Andrea Hirata",     "Fiksi",        2005, STATUS_DIPINJAM),
    _buku("BK003", "Pengantar Algoritma",       "Thomas H. Cormen",  "Teknologi",    2009, STATUS_DIPINJAM),
    _buku("BK004", "Dune",                      "Frank Herbert",     "Fiksi Ilmiah", 1965, STATUS_TERSEDIA),
    _buku("BK005", "Cosmos",                    "Carl Sagan",        "Sains",        1980, STATUS_TERSEDIA),
    _buku("BK006", "Sapiens",                   "Yuval Noah Harari", "Sejarah",      2011, STATUS_DIPINJAM),
]

## Struktur Folder

```
main.py              # menu utama
data/
  koleksi.py         # data koleksi buku dan fungsi cari_by_kode()
  riwayat.py         # Doubly Linked List riwayat dan catat_riwayat()
  undo.py            # class Stack, stack_undo, rekam_undo()
utils/
  validasi.py        # validasi input (tidak kosong, tahun, konfirmasi y/n)
  tampilan_tabel.py  # format tabel buku yang dipakai bersama
fitur/
  tambah.py          # F1
  tampil.py          # F2
  cari.py            # F3
  status.py          # F4
  filter_genre.py    # F5
  hapus_buku.py      # F6 (hapus_data_buku, sisip_data_buku, hapus_buku)
  riwayat.py         # menu 7, 8, 9
  undo.py            # Undo (menu 10) dan Lihat aksi terakhir (menu 11)
```

## Pembagian Tugas

| Anggota | Tugas |
|---|---|
| (Fathir Wafi Ivansyah) | File fitur Hapus Buku dan Cari |
| (Giftfen Yurina Adventius) | File fitur filter_genre dan ulits/tampilan_tabel |
| (Azizah Nailah Ramadhani) | File fitur tambah buku baru dan update status buku |
| (iAhmad Yusuh Mahendra) | File koleksi.py dan fitur tampilkan semua buku |
| (Ghibran Maulana Surya) | File `main.py`, `validasi.py`, review dan merge Pull Request,README |

### Pembagian Tugas Tahap 3 (Undo)

| Anggota | Tugas |
|---|---|
| Giftfen Yurian Adventius | U1: class Stack dan `rekam_undo()` di `data/undo.py` |
| Azizah Nailah Ramadhani | U2: perekaman otomatis di `tambah.py`, `status.py`, `hapus_buku.py` |
| Fathir Wafi Ivansyah | Field `aksi_dibatalkan` di `data/riwayat.py` |
| Ahmad Yusuf Mahendra | U3 bagian 1: refactor tambah/status, Undo TAMBAH, PINJAM, KEMBALI |
| Ghibran Maulana Surya | U3 bagian 2 (Undo HAPUS), U5, menu 10 dan 11, uji wajib, README |

## Alur Kerja Git

Branch `main` berisi versi stabil. Pengembangan dan penginputan dilakukan di branch `develop`, dan setiap fitur dikerjakan di branch fitur masing-masing, lalu digabung lewat
Pull Request yang di-review ketua.