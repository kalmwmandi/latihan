barang = []

# 1. Input data barang
def input_data():
    print("Masukkan jumlah jenis barang:")
    jumlah_barang = int(input())

    for urutan in range(jumlah_barang):
        print("\nData barang ke-", urutan+1)
        nama_barang = input("Nama barang : ")
        kode_barang = input("Kode barang : ")
        stok_barang = int(input("Jumlah stok : "))

        barang.append({
            "nama": nama_barang,
            "kode": kode_barang,
            "stok": stok_barang
        })


# 2. Menampilkan semua barang
def tampilkan_semua():
    print("\n=== DAFTAR BARANG DI GUDANG ===")
    if len(barang) == 0:
        print("Belum ada data barang.")
    else:
        for nomor, detail in enumerate(barang):
            print(f"[{nomor}] Kode: {detail['kode']}, Nama: {detail['nama']}, Stok: {detail['stok']}")


# 3. Sorting stok
def sorting_stok():
    if len(barang) == 0:
        print("\nTidak bisa sorting karena tidak ada data.")
        return

    data_urut = sorted(barang, key=lambda item: item['stok'])
    print("\n=== DAFTAR BARANG YANG TELAH TERURUT ===")
    for urut_index, item in enumerate(data_urut):
        print(f"[{urut_index}] Kode: {item['kode']}, Nama: {item['nama']}, Stok: {item['stok']}")


# 4. Cari barang berdasarkan nama
def cari_barang():
    print("\nInput nama barang yang ingin dicari:")
    nama_dicari = input().lower()
    ketemu = False

    for detail in barang:
        if detail["nama"].lower() == nama_dicari:
            print(f"Barang ditemukan: Kode {detail['kode']}, Nama: {detail['nama']}, Stok {detail['stok']}")
            ketemu = True
            break

    if ketemu == False:
        print("Maaf, barang tidak ada pada inventory kami")


# 5. Laporan barang kritis
def laporan_kritis():
    batas_minimum = int(input("\nMasukkan batas minimum stok: "))

    print(f"\n=== LAPORAN BARANG KRITIS (stok < {batas_minimum}) ===")

    jumlah_kritis = 0
    for item in barang:
        if item["stok"] < batas_minimum:
            print(f"Kode: {item['kode']}, Nama: {item['nama']}, Stok: {item['stok']}")
            jumlah_kritis += 1

    print("Jumlah barang kritis:", jumlah_kritis)


# Eksekusi program berurutan
input_data()
tampilkan_semua()
sorting_stok()
cari_barang()
laporan_kritis()
