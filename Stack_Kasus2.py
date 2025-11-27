# Implementasi struktur data Stack
class Stack:
    def __init__(self):
        self.items = []

    def push(self, data):
        self.items.append(data)

    def pop(self):
        if not self.isEmpty():
            return self.items.pop()
        return None

    def peek(self):
        if not self.isEmpty():
            return self.items[-1]
        return None

    def isEmpty(self):
        return len(self.items) == 0


# penggunaan Stack sebagai fitur Undo
undo_stack = Stack()
undo_stack.push("Halo")
undo_stack.push("nama")
undo_stack.push("saya")
undo_stack.push("Alif")

print("Isi Stack saat ini:", undo_stack.items)

# Melakukan Undo
print("\nMelakukan Undo...")
aksi_dibatalkan = undo_stack.pop()
print("Kata yang dibatalkan:", aksi_dibatalkan)

print("Isi Stack setelah Undo:", undo_stack.items)

# Mengintip kata terakhir tanpa menghapusnya
print("\nKata terakhir saat ini (peek):", undo_stack.peek())
