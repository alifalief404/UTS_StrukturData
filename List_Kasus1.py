# List untuk inventaris toko
inventaris_toko = ["Sepatu Kets", "Kemeja Flanel", "Celana Jeans", "Jam Tangan"]

def tampilkan_inventaris():
    """Menampilkan seluruh isi inventaris."""
    if not inventaris_toko:
        print("\n[INFO] Inventaris kosong.")
        return
        
    print("\n--- INVENTARIS TOKO ---")
    for i, barang in enumerate(inventaris_toko):
        print(f"[{i+1}]. {barang}") 
    print("-----------------------")

def tambah_barang():
    """Menambahkan barang baru ke dalam List."""
    nama_barang = input("Masukkan nama barang baru: ").strip()
    if nama_barang:
        inventaris_toko.append(nama_barang) 
        print(f"\n[SUKSES] '{nama_barang}' berhasil ditambahkan.")
    else:
        print("\n[GAGAL] Nama barang tidak boleh kosong.")

def hapus_barang():
    """Menghapus barang berdasarkan nama."""
    tampilkan_inventaris()
    nama_barang = input("Masukkan nama barang yang ingin dihapus: ").strip()
    
    try:
        inventaris_toko.remove(nama_barang)
        print(f"\n[SUKSES] '{nama_barang}' berhasil dihapus.")
    except ValueError:
        print(f"\n[GAGAL] Barang dengan nama '{nama_barang}' tidak ditemukan.")

def perbarui_barang():
    """Memperbarui nama barang yang sudah ada."""
    tampilkan_inventaris()
    nama_lama = input("Masukkan nama barang lama yang ingin diubah: ").strip()
    
    try:
        indeks = inventaris_toko.index(nama_lama) 
        nama_baru = input(f"Masukkan nama baru untuk '{nama_lama}': ").strip()
        
        if nama_baru:
            inventaris_toko[indeks] = nama_baru 
            print(f"\n[SUKSES] Barang berhasil diubah dari '{nama_lama}' menjadi '{nama_baru}'.")
        else:
            print("\n[GAGAL] Nama barang baru tidak boleh kosong.")
            
    except ValueError:
        print(f"\n[GAGAL] Barang dengan nama '{nama_lama}' tidak ditemukan.")

# --- Menu Utama ---
def main():
    while True:
        print("\n====== MENU INVENTARIS ======")
        print("1. Tambah Barang")
        print("2. Hapus Barang")
        print("3. Perbarui Nama Barang")
        print("4. Tampilkan Inventaris")
        print("5. Keluar")
        print("=============================")
        
        pilihan = input("Masukkan pilihan (1-5): ")
        if pilihan == '1':
            tambah_barang()
        elif pilihan == '2':
            hapus_barang()
        elif pilihan == '3':
            perbarui_barang()
        elif pilihan == '4':
            tampilkan_inventaris()
        elif pilihan == '5':
            print("Terima kasih, program selesai.")
            break
        else:
            print("\nPilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()
