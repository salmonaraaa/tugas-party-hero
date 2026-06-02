class TabunganDigital:
    def __init__(self, nama_santri, saldo_awal=0):
        self.__nama = nama_santri
        self.__saldo = saldo_awal
    def lihat_nama(self):
        return self.__nama

    def lihat_saldo(self):
        return self.__saldo

    def isi_tabungan(self, jumlah):
        if jumlah > 0:
            self.__saldo += jumlah
            return True
        return False

    def tarik_saldo(self, jumlah):
        if jumlah > 0 and jumlah <= self.__saldo:
            self.__saldo -= jumlah
            return True
        return False
    
    def transfer_pulsa(self, nomor_telp, jumlah):
        if jumlah > 0 and jumlah <= self.__saldo:
            self.__saldo -= jumlah
            return True
        return False

nama = input("Masukkan nama santri: ")

try:
    saldo_awal = int(input("Masukkan saldo awal: Rp "))
except ValueError:
    saldo_awal = 0
    print("Input saldo tidak valid, saldo diatur menjadi 0.")

tabungan = TabunganDigital(nama, saldo_awal)

while True:
    print("\n=== MENU TABUNGAN DIGITAL ===")
    print(f"Santri  : {tabungan.lihat_nama()}")
    print(f"Saldo   : Rp {tabungan.lihat_saldo()}")
    print("------------------------------")
    print("1. Lihat Tabungan")
    print("2. Isi Tabungan")
    print("3. Tarik Saldo")
    print("4. Transfer (ke No. Telp)")
    print("5. End")

    pilihan = input("Masukkan pilihan (1-5): ")

    if pilihan == "1":
        print(f"Saldo {tabungan.lihat_nama()} saat ini: Rp {tabungan.lihat_saldo()}")

    elif pilihan == "2":
        try:
            jumlah = int(input("Masukkan jumlah isi tabungan: Rp "))
            if tabungan.isi_tabungan(jumlah):
                print(f"Berhasil menambah saldo Rp {jumlah}")
            else:
                print("Jumlah harus lebih dari 0!")
        except ValueError:
            print("Input harus berupa angka!")

    elif pilihan == "3":
        try:
            jumlah = int(input("Masukkan jumlah penarikan: Rp "))
            if tabungan.tarik_saldo(jumlah):
                print(f"Berhasil menarik Rp {jumlah}")
            else:
                print("Saldo tidak cukup atau jumlah tidak valid!")
        except ValueError:
            print("Input harus berupa angka!")

    elif pilihan == "4":
        nomor_tujuan = input("Masukkan nomor telepon tujuan: ")
        try:
            jumlah = int(input(f"Masukkan jumlah transfer ke {nomor_tujuan}: Rp "))
            if tabungan.transfer_pulsa(nomor_tujuan, jumlah):
                print(f"Transfer BERHASIL ke nomor {nomor_tujuan} sebesar Rp {jumlah}")
            else:
                print("Transfer GAGAL! Saldo tidak mencukupi atau jumlah tidak valid.")
        except ValueError:
            print("Input jumlah harus berupa angka!")

    elif pilihan == "5":
        print(f"Terima kasih {tabungan.lihat_nama()} telah menggunakan Tabungan Digital.")
        break

    else:
        print("Pilihan tidak valid!")