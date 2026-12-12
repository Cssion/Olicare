import csv
import os
from datetime import datetime,date

FOLDER_DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')

FILE_KENDARAAN = os.path.join(FOLDER_DATA, 'kendaraan.csv')
FILE_PENGGANTIAN = os.path.join(FOLDER_DATA, 'penggantian_oli.csv')

FIELD_KENDARAAN = [
    'id', 'username', 'pemilik', 'merek', 'tipe',
    'jenis', 'tahun', 'nomor_polisi', 'km',
    'km_ganti_terakhir', 'tanggal_ganti_terakhir',
    'oli_terakhir', 'interval_km', 'interval_hari',
    'km_diperbarui'
]

FIELD_PENGGANTIAN = [
    'id', 'id_kendaraan', 'username', 'tanggal',
    'km', 'oli', 'bengkel', 'harga', 'catatan'
]

DEFAULT_INTERVAL_KM = 2000
DEFAULT_INTERVAL_HARI = 90


def baca_csv(nama_file):
    if not os.path.exists(nama_file):
        return []

    with open(nama_file, 'r', newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file, skipinitialspace=True)
        return list(reader)


def simpan_csv(nama_file, field, data):
    with open(nama_file, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=field)
        writer.writeheader()
        writer.writerows(data)


def baca_kendaraan():
    return baca_csv(FILE_KENDARAAN)


def simpan_kendaraan(data):
    simpan_csv(FILE_KENDARAAN, FIELD_KENDARAAN, data)


def id_berikutnya(data):
    id_baru = 1
    for baris in data:
        id_lama = ke_angka(baris['id'])
        if id_lama is not None and id_lama >= id_baru:
            id_baru = id_lama + 1
    return id_baru


def ke_angka(teks):
    teks = str(teks).strip()
    if teks.isdigit():
        return int(teks)
    return None


def ke_tanggal(teks):
    try:
        tanggal = datetime.strptime(str(teks).strip(), '%Y-%m-%d').date()
        if tanggal.year > date.today().year:
            return None
        return tanggal
    except ValueError:
        return None


def format_rupiah(angka):
    if angka is None:
        return '-'
    return 'Rp' + format(angka, ',').replace(',', '.')


def format_km(angka):
    if angka is None:
        return '-'
    return format(angka, ',').replace(',', '.') + ' km'


def garis(panjang=60):
    print('-' * panjang)


def nama_kendaraan(k):
    return f"{k['merek']} {k['tipe']} ({k['nomor_polisi']})"


def kendaraan_milik(data, username):
    hasil = []
    for k in data:
        if k['username'].strip().lower() == username.strip().lower():
            hasil.append(k)
    return hasil


def pilih_kendaraan(daftar):
    if len(daftar) == 0:
        print('Kamu belum punya kendaraan. Tambahkan dulu di menu Data Kendaraan.')
        return None

    print('\nPilih kendaraan:')
    nomor = 1
    for k in daftar:
        print(f'{nomor}. {nama_kendaraan(k)}')
        nomor += 1
    print('0. Batal')

    pilihan = input('Nomor kendaraan: ')

    if not pilihan.strip().isdigit():
        print('Input harus berupa angka!')
        return None

    pilihan = int(pilihan)

    if pilihan == 0:
        return None
    if pilihan < 1 or pilihan > len(daftar):
        print('Nomor kendaraan tidak ada!')
        return None

    return daftar[pilihan - 1]
