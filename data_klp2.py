import datetime
import os

class SistemTol:
    def __init__(self):
        self.tarif_dasar = {
            "1": {"tipe": "Mobil Pribadi/Sedan", "harga": 50000,  "diskon": 0.50},
            "2": {"tipe": "Bus/Truk Kecil",      "harga": 100000, "diskon": 0.30},
            "3": {"tipe": "Truk Besar/Gandar",   "harga": 150000, "diskon": 0.25},
        }
        self.log_transaksi = []

    def bersihkan_layar(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def tampil_menu(self):
        print("\n--- SISTEM MANAJEMEN JALAN TOL (PROMO) ---")
        print("==========================================")
        print("  1. Lihat Tarif & Diskon")
        print("  2. Bayar Tol")
        print("  3. Riwayat Transaksi")
        print("  4. Hapus Riwayat")
        print("  5. Keluar")
        print("==========================================")

    def lihat_tarif(self):
        print("\n--- DAFTAR TARIF & DISKON ---")
        print("=" * 45)
        print(f"  {'Gol':<5} {'Tipe':<22} {'Harga':<12} {'Bayar'}")
        print("=" * 45)
        for kode, data in self.tarif_dasar.items():
            diskon_rp = int(data["harga"] * data["diskon"])
            bayar     = data["harga"] - diskon_rp
            print(f"  {kode:<5} {data['tipe']:<22} Rp{data['harga']:,}   -> Rp{bayar:,}")
        print("=" * 45)

    def cetak_struk(self, golongan, bayar, sisa, gerbang, harga_asli, besar_diskon):
        waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("\n" + "=" * 35)
        print("       STRUK PEMBAYARAN TOL       ")
        print("=" * 35)
        print(f"Gerbang      : {gerbang}")
        print(f"Waktu        : {waktu}")
        print(f"Gol          : {self.tarif_dasar[golongan]['tipe']}")
        print(f"Harga Normal : Rp{harga_asli:,}")
        print(f"Diskon       : Rp{besar_diskon:,}")
        print(f"Total Bayar  : Rp{(harga_asli - besar_diskon):,}")
        print("-" * 35)
        print(f"Uang Dibayar : Rp{bayar:,}")
        print(f"Kembalian    : Rp{sisa:,}")
        print("=" * 35)
        print("      TERIMA KASIH, HATI-HATI!      \n")

    def bayar_tol(self):
        print("\n--- PEMBAYARAN TOL ---")
        gerbang = input("Masukkan Nama Gerbang: ")

        print("\nPilih Golongan Kendaraan:")
        for kode, data in self.tarif_dasar.items():
            print(f"  {kode}. {data['tipe']} - Rp{data['harga']:,}")

        golongan = input("\nMasukkan golongan (1/2/3): ").strip()
        if golongan not in self.tarif_dasar:
            print("Golongan tidak valid!")
            return

        harga_asli   = self.tarif_dasar[golongan]["harga"]
        besar_diskon = int(harga_asli * self.tarif_dasar[golongan]["diskon"])
        total_bayar  = harga_asli - besar_diskon

        print(f"\nTotal yang harus dibayar: Rp{total_bayar:,}")

        while True:
            try:
                bayar = int(input("Masukkan uang bayar      : Rp"))
                if bayar < total_bayar:
                    print(f"Uang kurang! Minimal Rp{total_bayar:,}")
                else:
                    break
            except ValueError:
                print("Masukkan angka yang valid!")

        sisa = bayar - total_bayar
        self.cetak_struk(golongan, bayar, sisa, gerbang, harga_asli, besar_diskon)

        self.log_transaksi.append({
            "gerbang"  : gerbang,
            "golongan" : self.tarif_dasar[golongan]["tipe"],
            "total"    : total_bayar,
        })

    def lihat_riwayat(self):
        if not self.log_transaksi:
            print("\n  Belum ada transaksi.")
            return

        total_semua = sum(t["total"] for t in self.log_transaksi)
        print(f"\n--- RIWAYAT TRANSAKSI ({len(self.log_transaksi)} transaksi) ---")
        print("=" * 50)
        for i, t in enumerate(self.log_transaksi, 1):
            print(f"  {i}. {t['gerbang']:<18} {t['golongan']:<22} Rp{t['total']:,}")
        print("=" * 50)
        print(f"  Total Pendapatan : Rp{total_semua:,}")
        print("=" * 50)

    def hapus_riwayat(self):
        if not self.log_transaksi:
            print("\n  Tidak ada riwayat untuk dihapus.")
            return
        konfirmasi = input("\nYakin hapus semua riwayat? (y/t): ").strip().lower()
        if konfirmasi == "y":
            self.log_transaksi.clear()
            print("  Riwayat berhasil dihapus.")
        else:
            print("  Batal.")

    def mulai_simulasi(self):
        self.bersihkan_layar()
        print("==========================================")
        print("    SELAMAT DATANG DI SISTEM TOL UNM")
        print("       HIMABISDIG - Data Bridge 2026")
        print("==========================================")

        while True:
            self.tampil_menu()
            pilihan = input("Pilih menu (1-5): ").strip()

            match pilihan:
                case "1":
                    self.lihat_tarif()
                case "2":
                    self.bayar_tol()
                case "3":
                    self.lihat_riwayat()
                case "4":
                    self.hapus_riwayat()
                case "5":
                    print("\nTerima kasih! Sampai jumpa.\n")
                    break
                case _:
                    print("Pilihan tidak valid, masukkan angka 1-5.")


sistem = SistemTol()
sistem.mulai_simulasi()