
class Queue:
    """Struktur data antrean dengan prinsip FIFO."""

    def __init__(self):
        self.data = []

    def enqueue(self, pemesan):
        """Menambahkan pemesan ke belakang antrean."""
        self.data.append(pemesan)

    def dequeue(self):
        """Mengeluarkan pemesan paling depan."""
        if self.is_empty():
            return None
        return self.data.pop(0)

    def front(self):
        """Melihat pemesan paling depan."""
        if self.is_empty():
            return None
        return self.data[0]

    def is_empty(self):
        """Mengecek apakah antrean kosong."""
        return len(self.data) == 0

    def size(self):
        """Menghitung jumlah pemesan."""
        return len(self.data)

    def to_list(self):
        """Mengembalikan isi antrean dalam bentuk list."""
        return self.data.copy()


# Dictionary untuk menyimpan antrean berdasarkan kode buku.
# Contoh: {"BK001": Queue(), "BK002": Queue()}
antrean_buku = {}


def jumlah_pemesan(kode_buku):
    """Menghitung jumlah pemesan dalam antrean suatu buku."""
    antrean = antrean_buku.get(kode_buku)

    if antrean is None:
        return 0

    return antrean.size()


def bisa_dipinjam_langsung(kode_buku):
    """Mengecek apakah tidak ada pemesan yang mengantre."""
    return jumlah_pemesan(kode_buku) == 0
