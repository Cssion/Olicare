import os
import csv

from Utilitas.Judul import Judul
from Utilitas.Rapihkan_Text import text
from Utilitas.Helper_Data import (
    FILE_PENGGANTIAN, FIELD_PENGGANTIAN,
    baca_csv, simpan_csv, baca_kendaraan, simpan_kendaraan
)

CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'akun.csv')
FIELD = ['nama', 'username', 'password', 'role']
ROLE_VALID = ['admin', 'user']


def readFile():
    with open(CSV_FILE, 'r', newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file, skipinitialspace=True)
        return list(reader)


def writeFile(users):
    with open(CSV_FILE, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=FIELD)
        writer.writeheader()
        writer.writerows(users)


def ganti_username_di_data_lain(lama, baru):
    kendaraan = baca_kendaraan()
    for k in kendaraan:
        if k['username'] == lama:
            k['username'] = baru
    simpan_kendaraan(kendaraan)

    penggantian = baca_csv(FILE_PENGGANTIAN)
    for p in penggantian:
        if p['username'] == lama:
            p['username'] = baru
    simpan_csv(FILE_PENGGANTIAN, FIELD_PENGGANTIAN, penggantian)


def lihatUser():
    user = readFile()

    print(f"{'NAMA':<20}{'USERNAME':<20}{'ROLE':<20}")
    print("-" * 60)
    for u in user:
        print(f"{u['nama']:<20}{u['username']:<20}{u['role']:<20}")


def updateUser(users):
    lihatUser()
    username = text(input("Masukan Username Dari User Untuk Mengupdate Data: "))

    for u in users:
        if u['username'].lower() == username:
            field = text(input("Masukan Field Data Yang Akan Diupdate nama / username / role: "))

            if field == 'nama':
                u['nama'] = text(input("Masukan Nama Dari User: "))

            elif field == 'username':
                new_username = input("Masukan username baru user (username harus unique): ").strip()
                if new_username == "":
                    print("Username tidak boleh kosong.")
                    return
                if any(x['username'].lower() == new_username.lower() for x in users):
                    print("Username sudah dipakai.")
                    return
                ganti_username_di_data_lain(u['username'], new_username)
                u['username'] = new_username

            elif field == 'role':
                role_baru = text(input("Masukan Role Baru (admin / user): "))
                if role_baru not in ROLE_VALID:
                    print("Role harus admin atau user.")
                    return
                u['role'] = role_baru

            else:
                print("Field tidak valid")
                return

            writeFile(users)
            print("User berhasil diubah")
            return

    print("User tidak ditemukan")


def deleteUser(users):
    lihatUser()
    username = text(input("Masukan username dari user yang ingin dihapus: "))

    for u in users:
        if u['username'].lower() == username:
            konfirmasi = text(input(f"Apakah anda yakin ingin menghapus user {u['username']}? y/n: "))
            if konfirmasi != 'y':
                print("Penghapusan Dibatalkan")
                return
            users.remove(u)
            writeFile(users)
            print("User Berhasil Dihapus")
            return

    print("User tidak ditemukan")


def kelola_user():
    while True:
        users = readFile()

        Judul("KELOLA DASAR USER")
        print("1. Lihat Data User")
        print("2. Update Data User")
        print("3. Hapus Data User")
        print("0. Kembali")
        userChoose = text(input("Silahkan Pilih Operasi Yang Ingin Dilakukan: "))

        if userChoose == "1":
            lihatUser()
        elif userChoose == "2":
            updateUser(users)
        elif userChoose == "3":
            deleteUser(users)
        elif userChoose == "0":
            break
        else:
            print("Pilihan Invalid")
