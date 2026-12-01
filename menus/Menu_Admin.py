from Utilitas.Judul import Judul
from Utilitas.Rapihkan_Text import text
from Utilitas.Kelola_User import kelola_user
from services.Pencatatan_Kilometer import menu_kilometer
from services.Cek_Jadwal_ganti_Oli import menu_jadwal_oli
from services.Rekomendasi_Oli import menu_produk_oli


def menu_admin(username):
    while True:
        Judul("MENU ADMIN")
        print("1. Kelola Data User")
        print("2. Lihat Kilometer Kendaraan")
        print("3. Lihat Jadwal Ganti Oli Kendaraan")
        print("4. Kelola Data Produk Oli")
        print("5. Logout")

        userChoose = text(input("Pilih Operasi Yang Ingin Dilakukan: "))

        if userChoose == "1":
            kelola_user()
        elif userChoose == "2":
            menu_kilometer(username, "admin")
        elif userChoose == "3":
            menu_jadwal_oli(username, "admin")
        elif userChoose == "4":
            menu_produk_oli()
        elif userChoose == "5":
            print("Berhasil logout.")
            break
        else:
            print("Pilihan Invalid")
