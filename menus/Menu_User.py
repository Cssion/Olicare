from Utilitas.Rapihkan_Text import text
from services.Pengelola_Data_Kendaraan import tambah_kendaraan, lihat_kendaraan
from services.Catat_Ganti_Oli import catat_penggantian_oli
from services.Cek_Jadwal_ganti_Oli import menu_jadwal_oli
from services.Pencatatan_Kilometer import menu_kilometer
from services.Rekomendasi_Oli import rekomendasi_oli
from menus.Menu_Riwayat_Oli import tampilkan_riwayat_oli


def menu_user(username):
    isContinue = True
    while isContinue:
        print("\n=== MENU PENGGUNA ===")
        print("1. Pengelolaan Data Kendaraan")
        print("2. Catat Ganti Oli")
        print("3. Cek Jadwal Ganti Oli")
        print("4. Catat Kilometer")
        print("5. Rekomendasi Oli")
        print("6. Riwayat Ganti Oli")
        print("7. Logout")

        userChoose = text(input("Pilih Operasi Yang Ingin Dilakukan: "))
        if userChoose == "1":
                while isContinue:
                    print("\n=== PENGELOLAAN DATA KENDARAAN ===")
                    print("1. Tambah Kendaraan")
                    print("2. Lihat Kendaraan")
                    print("0. Kembali")

                    pilihan = text(input("Pilih menu: "))

                    if pilihan == "1":
                        tambah_kendaraan(username)
                    elif pilihan == "2":
                        lihat_kendaraan(username)
                    elif pilihan == "0":
                        break
                    else:
                        print("Input tidak valid")
                        continue
            

        elif userChoose == "2":
            catat_penggantian_oli(username)

        elif userChoose == "3":
            menu_jadwal_oli(username, "user")

        elif userChoose == "4":
            menu_kilometer(username, "user")

        elif userChoose == "5":
            rekomendasi_oli(username)

        elif userChoose == "6":
            tampilkan_riwayat_oli(username)

        elif userChoose == "7":
            print("Berhasil logout.")
            break

        else:
            print("Input tidak valid")
