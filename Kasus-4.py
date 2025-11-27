import time
import random

# Generate Data Pegawai (ribuan data)
pegawai = []
for i in range(1, 2001):  # buat 2000 data (bisa diubah)
    pegawai.append({
        "id_pegawai": random.randint(100, 999),   # id acak agar tidak terurut
        "nama": f"Pegawai_{i}",
        "divisi": random.choice(["IT", "HR", "Finance", "Operasional"]),
        "gaji": random.randint(5000000, 12000000)
    })

# Menmapilkanpilkan beberapa data awal (UNSORTED)
print("=== SAMPLE DATA PEGWAI (UNSORTED) ===")
for i in range(5):
    print(pegawai[i])
print()


# Mengurutkan berdasarkan id_pegawai
def insertion_sort(data):
    arr = data[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        # mengeser elemen yang lebih besar ke kanan
        while j >= 0 and arr[j]["id_pegawai"] > key["id_pegawai"]:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr

start_sort = time.time()
pegawai_sorted = insertion_sort(pegawai)
end_sort = time.time()

print("Waktu Sorting (Insertion Sort):", end_sort - start_sort, "detik\n")
print("=== SAMPLE DATA PEGAWAI (SORTED) ===")
for i in range(5):
    print(pegawai_sorted[i])
print()

# Linear Search
def linear_search(data, target_id):
    for item in data:
        if item["id_pegawai"] == target_id:
            return item
    return None

# Binary Search
def binary_search(data, target_id):
    left = 0
    right = len(data) - 1

    while left <= right:
        mid = (left + right) // 2

        if data[mid]["id_pegawai"] == target_id:
            return data[mid]
        elif data[mid]["id_pegawai"] < target_id:
            left = mid + 1
        else:
            right = mid - 1
    return None

target = pegawai_sorted[len(pegawai_sorted)//2]["id_pegawai"]
print(f"Mencari ID Pegawai: {target}\n")

# Linear Search
start_linear = time.time()
hasil_linear = linear_search(pegawai, target)
end_linear = time.time()

# Binary Search
start_binary = time.time()
hasil_binary = binary_search(pegawai_sorted, target)
end_binary = time.time()

print("Hasil Linear Search :", hasil_linear)
print("Waktu Linear Search :", end_linear - start_linear, "detik\n")

print("Hasil Binary Search :", hasil_binary)
print("Waktu Binary Search :", end_binary - start_binary, "detik\n")

print("=== Perbandingan ===")
print("Linear Search jauh lebih lambat karena O(n)")
print("Binary Search jauh lebih cepat karena O(log n) setelah data diurutkan")
