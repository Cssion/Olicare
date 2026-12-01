from datetime import date

from Utilitas.Helper_Data import (
    baca_kendaraan, simpan_kendaraan, ke_angka, garis,
    nama_kendaraan, kendaraan_milik, pilih_kendaraan
)


def ubah_km(username, koreksi):
    if koreksi:
        print("\n=== KOREKSI KILOMETER (SALAH KETIK) ===")
    else:
        print("\n=== PERBARUI KILOMETER ===")

    data = baca_kendaraan()
    kendaraan = pilih_kendaraan(kendaraan_milik(data, username))
    if kendaraan is None:
        return

    km_lama = ke_angka(kendaraan['km'])
    if km_lama is None:
        print(f"{nama_kendaraan(kendaraan)}: kilometer belum terisi.")
    else:
        print(f"{nama_kendaraan(kendaraan)}: kilometer sekarang {km_lama} km.")

    if koreksi:
        km_input = input("Kilometer yang BENAR: ")
    else:
        km_input = input("Kilometer odometer saat ini: ")

    km_baru = ke_angka(km_input)
    if km_baru is None:
        print("Input harus berupa angka bulat!")
        return

    if not koreksi and km_lama is not None and km_baru < km_lama:
        print(f"Kilometer tidak boleh lebih kecil dari {km_lama} km.")
        print("Kalau tadi salah ketik, pakai menu Koreksi kilometer.")
        return

    teks_lama = "-" if km_lama is None else km_lama
    print(f"\nKilometer {nama_kendaraan(kendaraan)}: {teks_lama} -> {km_baru} km")
    yakin = input("Simpan perubahan? (y/n): ")

    if yakin.lower() != "y":
        print("Perubahan dibatalkan.")
        return

    kendaraan['km'] = str(km_baru)
    kendaraan['km_diperbarui'] = date.today().isoformat()

    simpan_kendaraan(data)
    print("Kilometer berhasil disimpan!")


def perbarui_kilometer(username):
    ubah_km(username, False)


def koreksi_kilometer(username):
    ubah_km(username, True)


def cek_kilometer_saya(username):
    print("\n=== CEK KILOMETER ===")

    data = baca_kendaraan()
    kendaraan = pilih_kendaraan(kendaraan_milik(data, username))
    if kendaraan is None:
        return

    km = ke_angka(kendaraan['km'])
    diperbarui = kendaraan.get('km_diperbarui', '').strip()

    print(f"\nKendaraan       : {nama_kendaraan(kendaraan)}")
    if km is None:
        print("Kilometer       : belum terisi")
    else:
        print("Kilometer       :", km, "km")

    if diperbarui == "":
        print("Terakhir diubah : belum pernah diperbarui")
    else:
        print("Terakhir diubah :", diperbarui)


def tampilkan_tabel(daftar):
    garis()
    print(f"{'Username':<12}{'Kendaraan':<30}{'Km':>8}  {'Diperbarui'}")
    garis()
    for k in daftar:
        km = ke_angka(k['km'])
        teks_km = "-" if km is None else str(km)
        diperbarui = k.get('km_diperbarui', '').strip()
        if diperbarui == "":
            diperbarui = "-"
        print(f"{k['username']:<12}{nama_kendaraan(k):<30}{teks_km:>8}  {diperbarui}")
    garis()


def cek_semua_kilometer():
    print("\n=== KILOMETER SEMUA KENDARAAN ===")

    data = baca_kendaraan()
    if len(data) == 0:
        print("Belum ada data kendaraan.")
        return

    tampilkan_tabel(data)


def cek_kilometer_user():
    username = input("Masukkan username yang ingin dicek: ")

    data = baca_kendaraan()
    daftar = kendaraan_milik(data, username)

    if len(daftar) == 0:
        print("Data kendaraan user tersebut tidak ditemukan.")
        return

    print(f"\n=== KILOMETER {username.upper()} ===")
    tampilkan_tabel(daftar)


def menu_kilometer(username, role):
    """
    username : username yang sedang login
    role     : "admin" atau "user"
    """
    role = str(role).strip().lower()

    if role not in ("admin", "user"):
        print("Role tidak dikenali, akses ditolak.")
        return

    while True:
        print("\n=== MENU KILOMETER ===")

        if role == "admin":
            print("1. Lihat kilometer semua kendaraan")
            print("2. Lihat kilometer kendaraan milik user")
            print("0. Kembali")
            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                cek_semua_kilometer()
            elif pilihan == "2":
                cek_kilometer_user()
            elif pilihan == "0":
                break
            else:
                print("Pilihan tidak valid!")

        else:  # role user
            print("1. Perbarui kilometer")
            print("2. Cek kilometer")
            print("3. Koreksi kilometer (salah ketik)")
            print("0. Kembali")
            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                perbarui_kilometer(username)
            elif pilihan == "2":
                cek_kilometer_saya(username)
            elif pilihan == "3":
                koreksi_kilometer(username)
            elif pilihan == "0":
                break
            else:
                print("Pilihan tidak valid!")
