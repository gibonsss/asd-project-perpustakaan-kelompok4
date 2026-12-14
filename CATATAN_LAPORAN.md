# Catatan untuk Laporan Akhir Tahap 2

Kelompok 4, Sistem Perpustakaan Mini. Poin 4 dan 5 perlu dilengkapi kelompok dengan pengalaman dan bukti sendiri.

---

## Tahap 2: Riwayat (Linked List)

### 1. Struktur data dan alasannya
Riwayat terus bertambah di belakang dan jarang diakses lewat nomor urut. Ukurannya tidak perlu diperkirakan di awal, dan menambah catatan tidak membutuhkan penggeseran data. Karena itu Linked List cocok. Ini kebalikan dari data utama buku yang sering dicari dan dibaca, yang cocok memakai array.
Singly Linked List ditingkatkan menjadi Doubly Linked List (pointer `prev` dan `tail`) karena R4 (tampil N terbaru) membutuhkan penelusuran dari catatan terbaru ke belakang. Dengan `tail` dan `prev`, penelusuran langsung mulai dari ujung. `judul` disimpan di tiap catatan supaya riwayat tetap terbaca walau buku sudah dihapus.

### 2. Alternatif yang tidak dipilih
List Python biasa tidak dipilih karena pemakaian list tidak menunjukkan konsep node dan pointer yang menjadi tujuan materi. Untuk riwayat yang hanya bertambah di belakang, linked list dengan `tail` juga sudah memberi tambah di akhir yang O(1) tanpa bergantung pada penyimpanan array. Selain itu, ketentuan tugas melarang menyalin riwayat ke list lain hanya untuk menampilkannya.

### 3. Kompleksitas operasi
| Operasi | Big O |
|---|---|
| Catat (singly, tanpa tail) | O(n), harus berjalan dari head ke ujung |
| Catat (doubly, dengan tail) | O(1) |
| Tampilkan semua (R2) | O(n) |
| Filter per buku (R3) | O(n) |
| Tampil N terbaru (R4) | O(min(N, n)), mulai dari tail lalu mundur lewat `prev` |

### 4. Satu kendala dan solusinya
(Diisi kelompok. Contoh: menyatukan pencatatan ke satu fungsi `catat_riwayat()` agar tidak disalin ke tiap fitur, atau mengelola pointer `prev` dan `tail` saat menyisipkan node.)

### 5. Bukti
(Diisi kelompok: link commit penting atau tangkapan layar R1 sampai R4.)

---

# Catatan untuk Laporan Akhir Tahap 3

## Tahap 3: Undo (Stack)

### 1. Struktur data dan alasannya
Undo membatalkan aksi dari yang paling baru, sehingga cocok dengan prinsip LIFO milik Stack. Tiap entri undo menyimpan: `aksi`, `kode_buku`, `data_pulih`, dan `posisi`.
- TAMBAH: `data_pulih = "-"`. Cukup kode buku untuk menghapusnya kembali.
- PINJAM dan KEMBALI: `data_pulih` berisi status lama (teks), supaya status bisa dikembalikan.
- HAPUS: `data_pulih` berisi salinan seluruh data buku, dan `posisi` berisi indeks lamanya, supaya buku bisa disisipkan kembali di tempat semula.

Yang disimpan adalah data minimum yang cukup untuk membalikkan tiap aksi.

### 2. Alternatif yang tidak dipilih
- Queue tidak dipilih karena FIFO akan membatalkan aksi yang paling lama, bukan yang terakhir.
- Mengambil aksi dari riwayat Linked List tidak dipilih karena riwayat bersifat permanen dan terus bertambah, sedangkan daftar aksi yang masih bisa dibatalkan harus menyusut saat Undo. Riwayat juga tidak menyimpan data pemulih, misalnya salinan buku yang dihapus. Jika riwayat dipakai sebagai stack, catatan lama akan hilang dan jejaknya ikut lenyap.

### 3. Kompleksitas operasi
| Operasi | Big O | Alasan |
|---|---|---|
| push | O(1) | menambah di ujung stack |
| pop | O(1) | mengambil dari ujung stack |
| peek | O(1) | membaca ujung stack |
| Undo (bagian stack) | O(1) | satu pop |

Operasi stack semuanya O(1) karena hanya menyentuh satu ujung dan tidak ada penelusuran atau penggeseran. Catatan jujur: langkah memulihkan data bisa lebih mahal. Mencari buku berdasarkan kode di array koleksi O(n), dan menyisipkan kembali buku HAPUS pada `posisi` O(n) karena elemen digeser. Jadi hanya bagian stack yang O(1), sedangkan Undo keseluruhan mengikuti operasi pada koleksi.

### 4. Satu kendala dan solusinya
(Diisi kelompok. Contoh yang benar-benar muncul: Undo tidak boleh memanggil F1, F4, atau F6 secara langsung karena fitur itu mencatat riwayat dan merekam undo baru, sehingga stack tidak pernah habis. Solusinya memisahkan fungsi inti pengubah data, misalnya `ubah_status_buku`, `hapus_data_buku`, `sisip_data_buku`, dari pemanggilan `catat_riwayat()` dan `rekam_undo()`.)

### 5. Bukti
(Diisi kelompok: link commit penting atau tangkapan layar U1 sampai U5 dan uji wajib.)

# Catatan Laporan Akhir Tahap 4 

## Tahap 4 : Antrean Pemesanan dengan Queue

Draf awal untuk lima hal yang diminta Addendum 4 bagian 6. Poin 4 dan 5 perlu disesuaikan dengan pengalaman kelompok.

### 1. Struktur data dan alasannya
Antrean pemesanan memakai Queue (FIFO) karena anggota yang paling lama menunggu harus dilayani lebih dulu, dan pemesan baru selalu masuk dari belakang. Setiap buku punya objek Queue sendiri, disimpan di dictionary `antrean_buku = {kode_buku: Queue}`.
Satu antrean per buku dipilih karena pada satu antrean global, pemesan di depan yang bukunya masih Dipinjam akan menahan semua orang di belakangnya, termasuk pemesan buku lain yang sudah dikembalikan. Dengan antrean per buku, FIFO hanya berlaku di antara anggota yang menginginkan buku yang sama.
Setiap elemen antrean adalah dictionary `{"no_pesan": int, "nama_pemesan": str, "kode_buku": str}`. `no_pesan` adalah nomor urut pemesanan untuk seluruh sistem, naik hanya saat pemesan berhasil masuk.

### 2. Alternatif yang tidak dipilih
- **Stack**: yang dilayani justru pemesan terakhir (LIFO), sehingga anggota yang paling lama menunggu terus tertunda. Itu tidak adil.
- **List dengan `pop(0)`**: hasilnya benar, tetapi `pop(0)` bersifat O(n) karena semua elemen di belakangnya bergeser. Kami memakai `collections.deque` dengan `popleft()` yang O(1).
- **Satu antrean global**: dibahas di poin 1.

### 3. Kompleksitas
`enqueue`, `dequeue`, dan `front` semuanya O(1): `deque` hanya menyentuh ujung antrean (`append`, `popleft`, indeks 0), tidak ada elemen yang digeser. Mengecek jumlah pemesan sebuah buku juga O(1): cukup satu pencarian dictionary dan `len()` dari `deque`. `to_list()` dan menampilkan antrean O(n) karena menyalin seluruh isi.

### 4. Satu kendala dan solusinya (isi sesuai pengalaman kelompok)
Kandidat 1: import melingkar. F4 dan F6 perlu memeriksa antrean, sedangkan fitur layani perlu memanggil `ubah_status_buku` dari `status.py`. Solusinya: `data/antrean.py` hanya berisi Queue, dictionary, dan fungsi bantu tanpa meng-import modul `fitur`, sehingga arah import hanya satu arah.
Kandidat 2: interaksi dengan Undo. Mendaftar ke antrean atau meminjamkan dari antrean mengubah keadaan yang tidak diketahui Undo. Solusinya: stack undo dikosongkan (`clear()`) setiap antrean berubah, dan Q3 maupun Q4 tidak direkam sebagai entri undo.
Kandidat 3: urutan operasi di Q4. `front()` dipakai untuk melihat pemesan, dan `dequeue()` baru dipanggil setelah petugas memilih y atau t, supaya pemesan tidak hilang bila buku ternyata masih Dipinjam.

### 5. Bukti (lengkapi)
- Tangkapan layar enam uji wajib (a sampai f) yang dijalankan lewat menu, ditambah Q6 (menu 14) dan alur lengkap.
- Tangkapan layar menu 12, 13, dan 14 saat dijalankan, serta riwayat (menu 7) yang menampilkan `PINJAM_ANTREAN`.
- Link commit penting dari tiap anggota.