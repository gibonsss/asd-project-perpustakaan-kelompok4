class Stack:
    def __init__(self):
        self._isi = []

    def push(self, item):
        """Menambahkan elemen ke puncak (ujung belakang) stack."""
        self._isi.append(item)

    def pop(self):
        """Menghapus dan mengembalikan elemen paling atas. Aman jika stack kosong."""
        if self.is_empty():
            return None
        return self._isi.pop()

    def peek(self):
        """Melihat elemen paling atas tanpa menghapusnya. Aman jika stack kosong."""
        if self.is_empty():
            return None
        return self._isi[-1]

    def is_empty(self):
        """Mengembalikan True jika stack kosong, False jika berisi."""
        return len(self._isi) == 0

    def size(self):
        """Mengembalikan jumlah elemen di dalam stack."""
        return len(self._isi)

    def clear(self):
        """Mengosongkan seluruh isi stack (dipakai Q3 dan Q4 pilihan y)."""
        self._isi.clear()

# Stack bersama untuk menyimpan riwayat aksi undo
stack_undo = Stack()

def rekam_undo(aksi, kode_buku, data_pulih=None, posisi=None):
    """Membungkus detail aksi ke dalam dictionary lalu mendorongnya ke stack_undo."""
    catatan = {
        "aksi": aksi,
        "kode_buku": kode_buku,
        "data_pulih": data_pulih,
        "posisi": posisi
    }
    stack_undo.push(catatan)