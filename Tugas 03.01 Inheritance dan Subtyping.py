# CLASS INDUK
class Barang:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok

    # METHOD MENJUAL BARANG
    def jual(self, jumlah):
        if jumlah <= self.stok:
            self.stok -= jumlah
            print(f"✅ {jumlah} {self.nama} berhasil dijual.")
        else:
            print("❌ Stok tidak cukup!")

    # METHOD MENGURANGI STOK
    def kurangi_stok(self, jumlah):
        if jumlah <= self.stok:
            self.stok -= jumlah
            print(f"✅ Stok {self.nama} berhasil dikurangi sebanyak {jumlah}.")
        else:
            print("❌ Jumlah melebihi stok!")

    def kategori(self):
        return "Barang Umum"


# CLASS INHERITANCE - MAKANAN
class Makanan(Barang):
    def __init__(self, nama, harga, stok):
        super().__init__(nama, harga, stok)

    def kategori(self):
        return "Makanan"


# CLASS INHERITANCE - MINUMAN
class Minuman(Barang):
    def __init__(self, nama, harga, stok):
        super().__init__(nama, harga, stok)

    def kategori(self):
        return "Minuman"


# CLASS INHERITANCE - ELEKTRONIK
class Elektronik(Barang):
    def __init__(self, nama, harga, stok):
        super().__init__(nama, harga, stok)

    def kategori(self):
        return "Elektronik"


# CLASS TOKO
class Toko:
    def __init__(self, nama_toko):
        self.nama_toko = nama_toko
        self.daftar_barang = []

    # TAMBAH BARANG
    def tambah_barang(self, barang):
        self.daftar_barang.append(barang)
        print(f"✅ {barang.nama} berhasil ditambahkan!\n")

    # KURANGI STOK BARANG
    def kurangi_barang(self, nama_barang, jumlah):
        for barang in self.daftar_barang:
            if barang.nama.lower() == nama_barang.lower():
                barang.kurangi_stok(jumlah)
                return

        print("❌ Barang tidak ditemukan!")

    # TAMPILKAN BARANG
    def tampilkan_barang(self):

        if len(self.daftar_barang) == 0:
            print("\n❌ Belum ada barang!")
            return

        print("\n" + "=" * 70)
        print(f"        DAFTAR BARANG {self.nama_toko}")
        print("=" * 70)

        print(f"{'No':<3} {'Nama':<15} {'Harga':<10} {'Stok':<6} {'Kategori':<12}")
        print("-" * 70)

        for i, barang in enumerate(self.daftar_barang, 1):
            print(f"{i:<3} {barang.nama:<15} {barang.harga:<10} {barang.stok:<6} {barang.kategori():<12}")

        print("=" * 70)

    # JUAL BARANG
    def jual_barang(self, nama_barang, jumlah):
        for barang in self.daftar_barang:
            if barang.nama.lower() == nama_barang.lower():
                barang.jual(jumlah)
                return

        print("❌ Barang tidak ditemukan!")

    # HAPUS BARANG
    def hapus_barang(self, nama_barang):

        for barang in self.daftar_barang:

            if barang.nama.lower() == nama_barang.lower():

                self.daftar_barang.remove(barang)

                print(f"✅ Barang {barang.nama} berhasil dihapus!")
                return

        print("❌ Barang tidak ditemukan!")


# VALIDASI INPUT ANGKA
def input_angka(pesan):

    while True:

        try:
            nilai = int(input(pesan))

            if nilai < 0:
                print("❌ Tidak boleh negatif!")
                continue

            return nilai

        except ValueError:
            print("❌ Harus berupa angka!")


# PROGRAM UTAMA
def main():

    print("=" * 50)
    print("      SISTEM INVENTARIS TOKO")
    print("=" * 50)

    nama_toko = input("Masukkan nama toko: ")

    toko = Toko(nama_toko)

    while True:

        print("\n===== MENU =====")
        print("1. Tambah Barang")
        print("2. Kurangi Stok Barang")
        print("3. Tampilkan Barang")
        print("4. Jual Barang")
        print("5. Hapus Barang")
        print("6. Keluar")

        pilihan = input("Pilih menu: ")

        # MENU TAMBAH BARANG
        if pilihan == "1":

            print("\n1. Makanan")
            print("2. Minuman")
            print("3. Elektronik")

            jenis = input("Pilih jenis barang: ")

            nama = input("Nama barang: ")
            harga = input_angka("Harga barang: ")
            stok = input_angka("Stok barang: ")

            if jenis == "1":
                barang = Makanan(nama, harga, stok)

            elif jenis == "2":
                barang = Minuman(nama, harga, stok)

            elif jenis == "3":
                barang = Elektronik(nama, harga, stok)

            else:
                print("❌ Pilihan tidak valid!")
                continue

            toko.tambah_barang(barang)

        # MENU KURANGI STOK
        elif pilihan == "2":

            nama_barang = input("Nama barang yang ingin dikurangi: ")
            jumlah = input_angka("Jumlah pengurangan stok: ")

            toko.kurangi_barang(nama_barang, jumlah)

        # MENU TAMPILKAN BARANG
        elif pilihan == "3":
            toko.tampilkan_barang()

        # MENU JUAL BARANG
        elif pilihan == "4":

            nama_jual = input("Nama barang yang dijual: ")
            jumlah = input_angka("Jumlah yang dijual: ")

            toko.jual_barang(nama_jual, jumlah)

        # MENU HAPUS BARANG
        elif pilihan == "5":

            nama_hapus = input("Masukkan nama barang yang ingin dihapus: ")

            toko.hapus_barang(nama_hapus)

        # MENU KELUAR
        elif pilihan == "6":
            print("Terima kasih telah menggunakan sistem!")
            break

        else:
            print("❌ Menu tidak tersedia!")


# MENJALANKAN PROGRAM
if __name__ == "__main__":
    main()