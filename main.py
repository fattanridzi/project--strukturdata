import csv
from collections import deque

FILE_CSV = "tiket.csv"

# Queue untuk antrean pemesan
antrian = deque()

# Hash Map untuk menyimpan data tiket
data_tiket = {}

# ==========================
# LOAD DATA DARI CSV
# ==========================
def load_data():
    try:
        with open(FILE_CSV, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                data_tiket[row["id_tiket"]] = {
                    "nama": row["nama"],
                    "jenis": row["jenis"],
                    "jumlah": int(row["jumlah"])
                }
                antrian.append(row["id_tiket"])
    except FileNotFoundError:
        pass

# ==========================
# SIMPAN KE CSV
# ==========================
def simpan_data():
    with open(FILE_CSV, mode="w", newline="", encoding="utf-8") as file:
        fieldnames = ["id_tiket", "nama", "jenis", "jumlah"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for id_tiket, data in data_tiket.items():
            writer.writerow({
                "id_tiket": id_tiket,
                "nama": data["nama"],
                "jenis": data["jenis"],
                "jumlah": data["jumlah"]
            })

    print("\nData berhasil disimpan!")

# ==========================
# CREATE
# ==========================
def tambah_tiket():
    id_tiket = input("ID Tiket : ")

    if id_tiket in data_tiket:
        print("ID sudah digunakan!")
        return

    nama = input("Nama Pemesan : ")
    jenis = input("Jenis Tiket (VIP/Regular): ")
    jumlah = int(input("Jumlah Tiket : "))

    data_tiket[id_tiket] = {
        "nama": nama,
        "jenis": jenis,
        "jumlah": jumlah
    }

    antrian.append(id_tiket)

    print("Pemesanan berhasil ditambahkan!")

# ==========================
# READ
# ==========================
def tampil_data():
    if not data_tiket:
        print("\nData kosong!")
        return

    print("\n===== DATA PEMESANAN =====")
    print(f"{'ID':<10}{'Nama':<20}{'Jenis':<15}{'Jumlah'}")

    for id_tiket, data in data_tiket.items():
        print(
            f"{id_tiket:<10}"
            f"{data['nama']:<20}"
            f"{data['jenis']:<15}"
            f"{data['jumlah']}"
        )

# ==========================
# SEARCHING
# ==========================
def cari_tiket():
    keyword = input("Masukkan ID Tiket : ")

    if keyword in data_tiket:
        data = data_tiket[keyword]

        print("\nData Ditemukan")
        print("ID      :", keyword)
        print("Nama    :", data["nama"])
        print("Jenis   :", data["jenis"])
        print("Jumlah  :", data["jumlah"])
    else:
        print("Data tidak ditemukan!")

# ==========================
# UPDATE
# ==========================
def update_tiket():
    id_tiket = input("Masukkan ID yang akan diupdate : ")

    if id_tiket not in data_tiket:
        print("Data tidak ditemukan!")
        return

    nama = input("Nama Baru : ")
    jenis = input("Jenis Baru : ")
    jumlah = int(input("Jumlah Baru : "))

    data_tiket[id_tiket] = {
        "nama": nama,
        "jenis": jenis,
        "jumlah": jumlah
    }

    print("Data berhasil diperbarui!")

# ==========================
# DELETE
# ==========================
def hapus_tiket():
    id_tiket = input("Masukkan ID yang akan dihapus : ")

    if id_tiket not in data_tiket:
        print("Data tidak ditemukan!")
        return

    del data_tiket[id_tiket]

    if id_tiket in antrian:
        antrian.remove(id_tiket)

    print("Data berhasil dihapus!")

# ==========================
# SORTING
# ==========================
def urutkan_nama():
    hasil = sorted(
        data_tiket.items(),
        key=lambda item: item[1]["nama"]
    )

    print("\n===== DATA TERURUT =====")
    print(f"{'ID':<10}{'Nama':<20}{'Jenis':<15}{'Jumlah'}")

    for id_tiket, data in hasil:
        print(
            f"{id_tiket:<10}"
            f"{data['nama']:<20}"
            f"{data['jenis']:<15}"
            f"{data['jumlah']}"
        )

# ==========================
# QUEUE
# ==========================
def tampil_antrian():
    if not antrian:
        print("Antrean kosong!")
        return

    print("\n===== ANTREAN PEMESAN =====")

    nomor = 1

    for id_tiket in antrian:
        print(
            f"{nomor}. "
            f"{data_tiket[id_tiket]['nama']} "
            f"({id_tiket})"
        )
        nomor += 1

# ==========================
# MENU
# ==========================
def menu():
    load_data()

    while True:
        print("\n")
        print("=" * 35)
        print(" SISTEM PEMESANAN TIKET ")
        print("=" * 35)
        print("1. Tambah Pemesanan")
        print("2. Lihat Data")
        print("3. Cari Tiket")
        print("4. Update Tiket")
        print("5. Hapus Tiket")
        print("6. Urutkan Data")
        print("7. Lihat Antrean")
        print("8. Simpan Data")
        print("9. Keluar")

        pilihan = input("Pilih Menu : ")

        if pilihan == "1":
            tambah_tiket()

        elif pilihan == "2":
            tampil_data()

        elif pilihan == "3":
            cari_tiket()

        elif pilihan == "4":
            update_tiket()

        elif pilihan == "5":
            hapus_tiket()

        elif pilihan == "6":
            urutkan_nama()

        elif pilihan == "7":
            tampil_antrian()

        elif pilihan == "8":
            simpan_data()

        elif pilihan == "9":
            simpan_data()
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid!")

# ==========================
# MAIN PROGRAM
# ==========================
menu()