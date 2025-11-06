class Menu:
    def __init__(self):   #oop
        self.makanan_berat = {
            "M1": {"nama": "Nasi Goreng", "harga": 15000},
            "M2": {"nama": "Mie Goreng", "harga": 12000},
            "M3": {"nama": "Ayam Goreng", "harga": 20000}
        }
        
        self.minuman = {
            "D1": {"nama": "Es Teh", "harga": 5000},
            "D2": {"nama": "Es Jeruk", "harga": 6000},
            "D3": {"nama": "Air Mineral", "harga": 3000}
        }

class Pesanan: # loop
    def __init__(self):
        self.menu = Menu()
        self.pesanan = []
        self.total = 0

    def tampilkan_menu_makanan(self):
        print("\n=== Menu Makanan Berat ===")
        for kode, item in self.menu.makanan_berat.items():
            print(f"{kode}. {item['nama']} - Rp{item['harga']}")

    def tampilkan_menu_minuman(self):
        print("\n=== Menu Minuman ===")
        for kode, item in self.menu.minuman.items():
            print(f"{kode}. {item['nama']} - Rp{item['harga']}")

    def proses_pesanan(self):
        while True:
            nama_pembeli = input("\nMasukkan nama Anda: ")
            
            self.tampilkan_menu_makanan()
            kode_makanan = input("Masukkan kode makanan (M1/M2/M3): ").upper()
            
            if kode_makanan not in self.menu.makanan_berat:
                print("Kode makanan tidak valid!")
                continue

            while True:
                try:
                    jumlah_makanan = int(input("Masukkan jumlah porsi makanan: "))
                    if jumlah_makanan > 0:
                        break
                    print("Jumlah harus lebih dari 0!")
                except ValueError:
                    print("Masukkan angka yang valid!")
                
            self.tampilkan_menu_minuman()
            kode_minuman = input("Masukkan kode minuman (D1/D2/D3): ").upper()
            
            if kode_minuman not in self.menu.minuman:
                print("Kode minuman tidak valid!")
                continue

            while True:
                try:
                    jumlah_minuman = int(input("Masukkan jumlah minuman: "))
                    if jumlah_minuman > 0:
                        break
                    print("Jumlah harus lebih dari 0!")
                except ValueError:
                    print("Masukkan angka yang valid!")

            makanan = self.menu.makanan_berat[kode_makanan]
            minuman = self.menu.minuman[kode_minuman]
            
            total_makanan = makanan["harga"] * jumlah_makanan
            total_minuman = minuman["harga"] * jumlah_minuman
            
            self.pesanan.append({
                "nama_pembeli": nama_pembeli,
                "makanan": makanan["nama"],
                "jumlah_makanan": jumlah_makanan,
                "harga_makanan": makanan["harga"],
                "total_makanan": total_makanan,
                "minuman": minuman["nama"],
                "jumlah_minuman": jumlah_minuman,
                "harga_minuman": minuman["harga"],
                "total_minuman": total_minuman
            })

            self.tampilkan_pesanan()
            
            total_harga = total_makanan + total_minuman
            while True:
                try:
                    pembayaran = int(input(f"\nTotal yang harus dibayar: Rp{total_harga}\nMasukkan nominal pembayaran: Rp"))
                    if pembayaran >= total_harga:
                        kembalian = pembayaran - total_harga
                        print(f"Kembalian: Rp{kembalian}")
                        break
                    else:
                        print("Pembayaran kurang!")
                except ValueError:
                    print("Masukkan nominal yang valid!")

            tambah = input("\nIngin menambah pesanan? (y/t): ").lower()
            if tambah != 'y':
                print("\nTerima kasih telah memesan!")
                break

    def tampilkan_pesanan(self):
        print("\n=== Pesanan Anda ===")
        for p in self.pesanan:
            print(f"\nPemesan: {p['nama_pembeli']}")
            print(f"Makanan: {p['makanan']} x{p['jumlah_makanan']} (@Rp{p['harga_makanan']}) = Rp{p['total_makanan']}")
            print(f"Minuman: {p['minuman']} x{p['jumlah_minuman']} (@Rp{p['harga_minuman']}) = Rp{p['total_minuman']}")
            print(f"Total: Rp{p['total_makanan'] + p['total_minuman']}")

# Program utama
if __name__ == "__main__":
    pesanan = Pesanan()
    pesanan.proses_pesanan()