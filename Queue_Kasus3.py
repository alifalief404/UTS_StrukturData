# Implementasi Struktur Data Queue (Antrean)
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, data):
        """Menambahkan nasabah ke akhir antrean"""
        self.items.append(data)

    def dequeue(self):
        """Mengeluarkan nasabah dari depan antrean"""
        if not self.isEmpty():
            return self.items.pop(0)   # mengambil elemen paling depan
        return None

    def front(self):
        """Melihat nasabah paling depan tanpa mengeluarkan"""
        if not self.isEmpty():
            return self.items[0]
        return None

    def isEmpty(self):
        """Cek apakah antrean kosong"""
        return len(self.items) == 0

    def size(self):
        """Mengembalikan jumlah nasabah dalam antrean"""
        return len(self.items)


#SIMULASI ANTREAN BANK

queue_bank = Queue()

# Beberapa nasabah datang
queue_bank.enqueue("Andi")
queue_bank.enqueue("Budi")
queue_bank.enqueue("Citra")
queue_bank.enqueue("Dewi")

print("Antrean saat ini:", queue_bank.items)
print("Nasabah berikutnya:", queue_bank.front())
print("Jumlah nasabah:", queue_bank.size())

# Teller mulai memanggil nasabah (dequeue)
print("\nTeller memanggil nasabah...")
dipanggil_1 = queue_bank.dequeue()
print("Nasabah yang dipanggil:", dipanggil_1)

dipanggil_2 = queue_bank.dequeue()
print("Nasabah yang dipanggil:", dipanggil_2)

print("\nAntrean tersisa:", queue_bank.items)
print("Nasabah berikutnya:", queue_bank.front())
print("Jumlah nasabah:", queue_bank.size())
