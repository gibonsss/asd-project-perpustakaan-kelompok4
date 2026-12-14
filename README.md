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

Program menampilkan menu utama. Ketik angka menu (0 sampai 14), lalu tekan Enter.
Setelah sebuah fitur selesai, tekan Enter lagi untuk kembali ke menu.

## Langkah Penggunaan sebagai Petugas

Program ini dipakai oleh petugas perpustakaan. Pelanggan tidak mengoperasikan program; petugas yang mencatat permintaan mereka. Lihat kode buku di menu 2 sebelum memakai menu 4, 6, 12, atau 13, dan lihat antrean di menu 14 sebelum memakai menu 13.

Contoh alur pemesanan sampai peminjaman (data awal: BK002, BK003, dan BK006 berstatus Dipinjam):

1. Jalankan `python main.py`.
2. Ketik `2` untuk melihat daftar buku beserta statusnya.
3. Pelanggan ingin meminjam BK002 yang sedang Dipinjam. Ketik `12` (Pesan buku), masukkan kode `BK002` dan nama pelanggan, misalnya Rina. Ulangi untuk pelanggan kedua, misalnya Sari.
4. Ketik `14` (Lihat antrean pemesanan) untuk memastikan urutan: Rina di posisi 1, Sari di posisi 2.
5. Saat BK002 dikembalikan, ketik `4` (Update status buku), masukkan `BK002`, lalu konfirmasi `y`. Pengembalian berhasil dan program menampilkan pesan bahwa ada pemesan yang menunggu.
6. Ketik `13` (Layani pemesan), masukkan `BK002`. Pilih `y` untuk meminjamkan ke pemesan terdepan, `t` jika pemesan tidak jadi, atau `n` untuk kembali tanpa mengubah antrean.
7. Ketik `14` lagi. Antrean kini tinggal pemesan berikutnya.
8. Ketik `7` (Tampilkan riwayat) untuk melihat catatan `PINJAM_ANTREAN` beserta hitungannya di ringkasan.
9. Ketik `10` (Undo) atau `11` (Lihat aksi terakhir) untuk membatalkan atau melihat aksi terakhir. Setelah pesan buku atau layani pemesan berhasil, stack undo dikosongkan sehingga aksi sebelumnya tidak bisa dibatalkan lagi.
10. Ketik `0` untuk keluar. Data tidak disimpan, jadi program kembali ke data contoh saat dijalankan ulang.

## Fitur Tahap 1 (Manajemen Koleksi Buku)

- [x] **F1 Tambah Buku Baru**: validasi kode duplikat, field kosong, dan tahun terbit; status awal otomatis Tersedia
- [x] **F2 Tampilkan Semua Buku**: tabel koleksi dengan ringkasan total, Tersedia, dan Dipinjam
- [x] **F3 Cari Buku**: berdasarkan kode (exact match) atau judul (partial match, tidak case sensitive)
- [x] **F4 Update Status Buku**: status berganti otomatis antara Tersedia dan Dipinjam setelah konfirmasi (y/n)
- [x] **F5 Filter Buku Berdasarkan Genre**: partial match, tidak case sensitive
- [x] **F6 Hapus Buku**: buku berstatus Dipinjam tidak dapat dihapus; penghapusan memerlukan konfirmasi (y/n)

### Pembagian Tugas Tahap 1 (Manajemen Koleksi Buku)

| Anggota | Tugas |
|---|---|
| Fathir Wafi Ivansyah | File fitur Hapus Buku dan Cari |
| Giftfen Yurian Adventius | File fitur `filter_genre.py` dan `utils/tampilan_tabel.py` |
| Azizah Nailah Ramadhani | File fitur tambah buku baru dan update status buku |
| Ahmad Yusuf Mahendra | File `koleksi.py` dan fitur tampilkan semua buku |
| Ghibran Maulana Surya | File `main.py`, `validasi.py`, review dan merge Pull Request, README |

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

### Pembagian Tugas Tahap 3 (Undo)

| Anggota | Tugas |
|---|---|
| Giftfen Yurian Adventius | U1: class Stack dan `rekam_undo()` di `data/undo.py` |
| Azizah Nailah Ramadhani | U2: perekaman otomatis di `tambah.py`, `status.py`, `hapus_buku.py` |
| Fathir Wafi Ivansyah | Field `aksi_dibatalkan` di `data/riwayat.py` |
| Ahmad Yusuf Mahendra | U3 bagian 1: refactor tambah/status, Undo TAMBAH, PINJAM, KEMBALI |
| Ghibran Maulana Surya | U3 bagian 2 (Undo HAPUS), U5, menu 10 dan 11, uji wajib, README |

## Fitur Tahap 4 (Antrean Pemesanan dengan Queue)

Anggota yang ingin meminjam buku yang sedang Dipinjam mendaftar ke antrean buku itu. Saat buku dikembalikan, petugas meminjamkannya kepada pemesan yang paling lama menunggu (FIFO).

- [x] **Q1 Modul Queue dan Antrean per Buku**: class `Queue` buatan sendiri di `data/antrean.py` (enqueue, dequeue, front, is_empty, size, to_list) memakai `collections.deque`; satu Queue per buku dalam dictionary `{kode_buku: Queue}`; fungsi bantu `jumlah_pemesan()` dan `bisa_dipinjam_langsung()`
- [x] **Q2 Pemeriksaan Antrean pada F4 dan F6**: buku yang punya pemesan tidak bisa dipinjam langsung dan tidak bisa dihapus; pengembalian tetap normal dengan pesan tambahan
- [x] **Q3 Pesan Buku (menu 12)**: validasi kode dan nama, hanya buku yang tidak bisa dipinjam langsung yang boleh dipesan; stack undo dikosongkan saat berhasil
- [x] **Q4 Layani Pemesan (menu 13)**: pemesan terdepan dilihat dengan `front()`, lalu petugas memilih y (pinjamkan), t (pemesan tidak jadi), atau n (kembali); `dequeue()` hanya dipanggil setelah pilihan y atau t
- [x] **Q5 Catat Riwayat dan Kosongkan Stack Undo**: pilihan y dicatat sebagai `PINJAM_ANTREAN` (tampil di menu 7, 8, 9 beserta hitungannya di ringkasan) dan stack undo dikosongkan lewat `clear()`
- [x] **Q6 Lihat Antrean Pemesanan (menu 14)**: tabel antrean per buku dari `to_list()` dan pemesan berikutnya dari `front()`, tanpa mengubah antrean

### Pembagian Tugas Tahap 4 (Antrean Pemesanan)

| Anggota | Tugas |
|---|---|
| Fathir Wafi Ivansyah | Q1: class `Queue`, antrean per buku, dan fungsi bantu di `data/antrean.py` |
| Ahmad Yusuf Mahendra | Q2: pemeriksaan antrean di F4 (`status.py`) dan F6 (`hapus_buku.py`) |
| Azizah Nailah Ramadhani | Q3: Pesan buku (`fitur/pemesanan.py`) dan method `clear()` di `data/undo.py` |
| Giftfen Yurian Adventius | Q4 dan Q5: Layani pemesan (`fitur/layani_pemesan.py`), catat `PINJAM_ANTREAN`, kosongkan stack undo, dan ringkasan `PINJAM_ANTREAN` di tabel riwayat |
| Ghibran Maulana Surya | Q6: Lihat antrean (`fitur/lihat_antrean.py`), menu 12 sampai 14, uji wajib (a sampai f), README, review dan merge |

## Data Contoh

Program dimulai dengan 6 buku contoh (BK001 sampai BK006), tiga di antaranya
berstatus Dipinjam, sehingga seluruh fitur dapat langsung dicoba.

```python
koleksi_buku = [
    _buku("BK001", "Algoritma dan Pemrograman", "Rinaldi Munir",     "Teknologi",    2020, STATUS_TERSEDIA),
    _buku("BK002", "Laskar Pelangi",            "Andrea Hirata",     "Fiksi",        2005, STATUS_DIPINJAM),
    _buku("BK003", "Pengantar Algoritma",       "Thomas H. Cormen",  "Teknologi",    2009, STATUS_DIPINJAM),
    _buku("BK004", "Dune",                      "Frank Herbert",     "Fiksi Ilmiah", 1965, STATUS_TERSEDIA),
    _buku("BK005", "Cosmos",                    "Carl Sagan",        "Sains",        1980, STATUS_TERSEDIA),
    _buku("BK006", "Sapiens",                   "Yuval Noah Harari", "Sejarah",      2011, STATUS_DIPINJAM),
]
```

## Struktur Folder

```
main.py              # menu utama
data/
  koleksi.py         # data koleksi buku dan fungsi cari_by_kode()
  riwayat.py         # Doubly Linked List riwayat dan catat_riwayat()
  undo.py            # class Stack (termasuk clear()), stack_undo, rekam_undo()
  antrean.py         # class Queue, antrean per buku, jumlah_pemesan(), bisa_dipinjam_langsung()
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
  pemesanan.py       # Q3 Pesan buku (menu 12)
  layani_pemesan.py  # Q4 dan Q5 Layani pemesan (menu 13)
  lihat_antrean.py   # Q6 Lihat antrean pemesanan (menu 14)
```

## Alur Kerja Git

Branch `main` berisi versi stabil. Pengembangan dan penginputan dilakukan di branch `develop`, dan setiap fitur dikerjakan di branch fitur masing-masing, lalu digabung lewat
Pull Request yang di-review ketua.