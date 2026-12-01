from menus.akun import login, registrasi
from menus.Menu_Admin import menu_admin
from menus.Menu_User import menu_user
from Utilitas.Judul import Judul
from Utilitas.Rapihkan_Text import text


def main():
    Judul("OLICARE v1.0")

    while True:
        print("Silahkan Login / registrasi Terlebih Dulu")
        print("1. Login")
        print("2. Registrasi")
        print("3. Keluar")

        userInput = text(input("Masukan Pilihan Anda 1/2/3: "))

        if userInput == "1":
            user_login = login()

            if user_login is None:
                print("Proses Login Gagal")

            elif user_login['role'] == 'admin':
                Judul("DASHBOARD ADMIN")
                print(f"Selamat datang admin {user_login['username']}")
                menu_admin(user_login['username'])
                break

            elif user_login['role'] == 'user':
                Judul("DASHBOARD")
                print(f"Selamat datang {user_login['username']}")
                menu_user(user_login['username'])
                break

            else:
                print("Role akun tidak dikenali")

        elif userInput == "2":
            registrasi()

        elif userInput == "3":
            print("Terima Kasih Sudah Menggunakan OliCare")
            break

        else:
            print("Pilihan Invalid")


if __name__ == "__main__":
    main()
