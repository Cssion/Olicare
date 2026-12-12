import os

from Utilitas.Judul import Judul
from Utilitas.Rapihkan_Text import text
from Utilitas.Helper_Data import (
    FOLDER_DATA, baca_csv, simpan_csv, baca_kendaraan, id_berikutnya,
    ke_angka, format_rupiah, garis, nama_kendaraan, kendaraan_milik, pilih_kendaraan
)

FILE_PRODUK = os.path.join(FOLDER_DATA, 'produk_oli.csv')

FIELD_PRODUK = [
    'id', 'nama', 'merek', 'jenis', 'transmisi', 'viskositas',
    'spesifikasi', 'volume_kemasan', 'harga', 'catatan'
]

# Pilihan transmisi yang boleh diisi admin saat menambah produk oli.
# "semua" artinya oli itu cocok untuk motor matic maupun manual.
PILIHAN_TRANSMISI = ['matic', 'manual', 'semua']


# ======================================================================
# SISI PENGGUNA: REKOMENDASI OLI
# Produk yang ditampilkan dipilih dari jenis transmisi kendaraan pengguna
# (kolom 'jenis' di kendaraan.csv: matic / manual).
# ======================================================================
def transmisi_produk(produk):
    """Transmisi yang cocok untuk satu produk. Kalau kosong (data lama), dianggap 'semua'."""
    transmisi = text(produk.get('transmisi') or "")
    if transmisi == "":
        return "semua"
    return transmisi


def cari_produk_cocok(transmisi_kendaraan, daftar_produk):
    """Mengambil produk oli yang cocok untuk transmisi kendaraan."""
    hasil = []
    for p in daftar_produk:
        transmisi_p = transmisi_produk(p)
        if transmisi_p == transmisi_kendaraan or transmisi_p == "semua":
            hasil.append(p)
    return hasil


def tampilkan_rekomendasi(kendaraan, transmisi, daftar_produk_cocok):
    print(f"\nKendaraan : {nama_kendaraan(kendaraan)}")
    print(f"Transmisi : {transmisi}")

    print("\n=== REKOMENDASI OLI ===")
    nomor = 1
    for p in daftar_produk_cocok:
        garis()
        print(f"{nomor}. {p['nama']} ({p['merek']})")
        print(f"   Jenis oli          : {p['jenis']}")
        print(f"   Viskositas         : {p['viskositas']}")
        print(f"   Spesifikasi        : {p['spesifikasi']}")
        print(f"   Ukuran kemasan     : {p['volume_kemasan']}")
        print(f"   Cocok untuk        : motor bertransmisi {transmisi_produk(p)}")
        print(f"   Harga              : {format_rupiah(ke_angka(p['harga']))}")

        if (p['catatan'] or "").strip() != "":
            print(f"   Catatan            : {p['catatan']}")
        nomor += 1
    garis()
    print("Pilih oli yang sesuai, lalu catat di menu Catat Ganti Oli setelah penggantian.")


def rekomendasi_oli(username):
    """Fungsi utama rekomendasi oli, dipanggil dari Menu_User."""
    Judul("Rekomendasi Oli")

    data = baca_kendaraan()
    kendaraan = pilih_kendaraan(kendaraan_milik(data, username))
    if kendaraan is None:
        return

    daftar_produk = baca_csv(FILE_PRODUK)
    if len(daftar_produk) == 0:
        print("Data produk oli belum tersedia. Hubungi admin.")
        return

    transmisi = text(kendaraan['jenis'])
    produk_cocok = cari_produk_cocok(transmisi, daftar_produk)
    if len(produk_cocok) == 0:
        print(f"\nBelum ada produk oli untuk motor bertransmisi {transmisi}.")
        print("Silakan hubungi admin.")
        return

    tampilkan_rekomendasi(kendaraan, transmisi, produk_cocok)


# ======================================================================
# SISI ADMIN: KELOLA PRODUK OLI
# ======================================================================
def cari_produk(id_produk, daftar_produk):
    """Mencari satu produk berdasarkan id. Kalau tidak ketemu, hasilnya None."""
    for p in daftar_produk:
        if p['id'].strip() == id_produk.strip():
            return p
    return None


def input_tidak_kosong(pertanyaan):
    """Mengulang pertanyaan sampai pengguna mengisi sesuatu."""
    while True:
        isi = input(pertanyaan).strip()
        if isi != "":
            return isi
        print("Isian tidak boleh kosong!")


def input_harga(pertanyaan):
    """Mengulang pertanyaan sampai harga berupa angka bulat."""
    while True:
        isi = input(pertanyaan).strip()
        if ke_angka(isi) is not None:
            return isi
        print("Harga harus berupa angka bulat (contoh: 50000)!")


def input_transmisi(pertanyaan):
    """Mengulang pertanyaan sampai jawabannya matic, manual, atau semua."""
    while True:
        isi = text(input(pertanyaan))
        if isi in PILIHAN_TRANSMISI:
            return isi
        print("Pilihan harus salah satu dari: " + ", ".join(PILIHAN_TRANSMISI))


def lihat_produk_oli():
    print("\n=== DATA PRODUK OLI ===")

    data = baca_csv(FILE_PRODUK)
    if len(data) == 0:
        print("Belum ada data produk oli.")
        return

    garis(80)
    print(f"{'ID':<4}{'Nama':<26}{'Merek':<10}{'Transmisi':<11}{'Visk.':<8}{'Kemasan':<9}{'Harga'}")
    garis(80)
    for p in data:
        print(
            f"{p['id']:<4}{p['nama']:<26}{p['merek']:<10}{transmisi_produk(p):<11}"
            f"{p['viskositas']:<8}{p['volume_kemasan']:<9}{format_rupiah(ke_angka(p['harga']))}"
        )
    garis(80)


def tambah_produk_oli():
    print("\n=== TAMBAH PRODUK OLI ===")

    nama = input_tidak_kosong("Nama produk: ")
    merek = input_tidak_kosong("Merek: ")
    jenis = input_tidak_kosong("Jenis (mineral/semi-sintetik/sintetik): ")
    transmisi = input_transmisi("Cocok untuk motor bertransmisi (matic/manual/semua): ")
    viskositas = input_tidak_kosong("Viskositas (contoh 10W-30): ")
    spesifikasi = input_tidak_kosong("Spesifikasi (contoh JASO MB): ")
    volume = input_tidak_kosong("Volume kemasan (contoh 0.8 L): ")
    harga = input_harga("Harga (angka saja): ")
    catatan = input("Catatan (boleh kosong): ").strip()

    data = baca_csv(FILE_PRODUK)

    data.append({
        'id': id_berikutnya(data),
        'nama': nama,
        'merek': merek,
        'jenis': jenis,
        'transmisi': transmisi,
        'viskositas': viskositas,
        'spesifikasi': spesifikasi,
        'volume_kemasan': volume,
        'harga': harga,
        'catatan': catatan
    })

    simpan_csv(FILE_PRODUK, FIELD_PRODUK, data)
    print("\nProduk oli berhasil disimpan!")


def ubah_produk_oli():
    print("\n=== UBAH PRODUK OLI ===")

    data = baca_csv(FILE_PRODUK)
    if len(data) == 0:
        print("Belum ada data produk oli.")
        return

    lihat_produk_oli()
    id_dipilih = input("Masukkan ID produk yang ingin diubah: ").strip()

    produk = cari_produk(id_dipilih, data)
    if produk is None:
        print("ID produk tidak ditemukan!")
        return

    bagian = ['nama', 'merek', 'jenis', 'transmisi', 'viskositas',
              'spesifikasi', 'volume_kemasan', 'harga', 'catatan']

    print(f"\nProduk: {produk['nama']}")
    nomor = 1
    for b in bagian:
        if b == 'transmisi':
            sekarang = transmisi_produk(produk)
        else:
            sekarang = produk[b]
        print(f"{nomor}. {b} (sekarang: {sekarang})")
        nomor += 1
    print("0. Batal")

    pilihan = input("Bagian yang ingin diubah: ").strip()
    if not pilihan.isdigit():
        print("Input harus berupa angka!")
        return
    pilihan = int(pilihan)

    if pilihan == 0:
        return
    if pilihan < 1 or pilihan > len(bagian):
        print("Pilihan tidak ada!")
        return

    nama_bagian = bagian[pilihan - 1]

    if nama_bagian == 'harga':
        nilai_baru = input_harga("Harga baru (angka saja): ")
    elif nama_bagian == 'transmisi':
        nilai_baru = input_transmisi("Transmisi baru (matic/manual/semua): ")
    elif nama_bagian == 'catatan':
        nilai_baru = input("Catatan baru: ").strip()
    else:
        nilai_baru = input_tidak_kosong(f"{nama_bagian} baru: ")

    produk[nama_bagian] = nilai_baru
    simpan_csv(FILE_PRODUK, FIELD_PRODUK, data)
    print("\nProduk oli berhasil diubah!")


def menu_produk_oli():
    """Menu admin untuk mengelola produk oli, dipanggil dari Menu_Admin."""
    while True:
        print("\n=== KELOLA PRODUK OLI ===")
        print("1. Lihat produk oli")
        print("2. Tambah produk oli")
        print("3. Ubah produk oli")
        print("0. Kembali")

        pilihan = text(input("Pilih menu: "))

        if pilihan == "1":
            lihat_produk_oli()
        elif pilihan == "2":
            tambah_produk_oli()
        elif pilihan == "3":
            ubah_produk_oli()
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid!")
