# Inisialisasi list kosong untuk menampung data
data_siswa = []

# --- FUNGSI-FUNGSI ---

def tampil_data():
    print("\n=== DATA SISWA ===")
    if not data_siswa:
        # kalau data_siswa masih kosng dia bakal kek gini
        print("Data masih kosong.")

    else:
        # data_siswa ada isinya / nggk kosong
        for siswa in data_siswa:
        # ambil satu2 data dari list data_siswa, yang isinya dictionary
        # terus tampilin isinya, bisa diakses berulangkali sesuai jumlah data
            print(f"ID: {siswa['id']} | Nama: {siswa['nama']} | Kelas: {siswa['kelas']}")
    print("====================")

def tambah_data():
    print("\n--- Tambah Data ---")
    # jadii,, kayakk... itu tuh inputnya ngga bisa seenaknya sendri, jadi ada aturanyaa. jadi kalo ngga bisa gini masih ada lagi cara lain
    
    try:
        id_siswa = int(input("Masukkan ID: "))
        nama = input("Masukkan Nama: ")
        kelas = int(input("Masukkan Kelas: "))

        # Simpan ke dictionary
        baru = {
            "id": id_siswa,
            "nama": nama,
            "kelas": kelas
        }
        data_siswa.append(baru)
        print("Data berhasil ditambahkan!")
    except ValueError:
        # kalo error, misalnya user ngasih inputan yang salah
        # ini contohnya kalo misalnya user ngasih inputan yang salah, misalnya ngasih huruf di kolom ID, dia bakal ngasih peringatan gini
        print("Error: ID harus berupa angka!")

def ubah_data():
    tampil_data()
    if data_siswa:
        id_cari = int(input("Masukkan ID data yang ingin diubah: "))
        ketemu = False
    if not ketemu:
            print("Datanyaa adaa, dan siap diubah.")

def hapus_data():
    tampil_data()
    if data_siswa:
        id_cari = int(input("Masukkan ID data yang ingin dihapus: "))
        for i in range(len(data_siswa)):
            if data_siswa[i]['id'] == id_cari:
                del data_siswa[i]
                print("Data berhasil dihapus!")
                return
        print("Data tidak ditemukan.")          

# --- PROGRAM UTAMA (WHILE LOOP) ---

while True:
    print("\n=== MENU HSI BS PROJO ===")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Ubah Data")
    print("4. Hapus Data")
    print("0. Keluar")

    pilihan = input("Pilih menu (0-4): ")
    
    if pilihan == '1':
        tambah_data()
    elif pilihan == '2':
        tampil_data()
    elif pilihan == '3':
        ubah_data()
    elif pilihan == '4':
        hapus_data()
    elif pilihan == '0':
        print("Terima kasih! Sampai jumpa lagi.")
        break
    else:
        print("Pilihan tidak valid!")