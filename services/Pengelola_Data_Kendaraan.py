from Utilitas.Rapihkan_Text import text
from Utilitas.Helper_Data import baca_kendaraan, simpan_kendaraan, id_berikutnya, ke_angka


def tambah_kendaraan(username):
    print("\n=== TAMBAH DATA KENDARAAN ===")

    pemilik = input("Nama pemilik: ").strip()
    merek = input("Merek kendaraan (yamaha/honda/suzuki..): ").strip()
    tipe = input("Tipe kendaraan (vario,beat,scoppy,..): ").strip()
    jenis = text(input("Jenis kendaraan / transmisi (matic/manual): "))
    tahun = input("Tahun kendaraan: ").strip()
    nomor_polisi = input("Nomor polisi: ").strip()
    km = input("Kilometer saat ini: ").strip()

    if not (pemilik and merek and tipe and jenis and nomor_polisi):
        print("Semua isian wajib diisi!")
        return

    if jenis not in ('matic', 'manual'):
        print("Jenis kendaraan harus 'matic' atau 'manual'!")
        return

    if ke_angka(tahun) is None or ke_angka(km) is None:
        print("Tahun dan kilometer harus berupa angka bulat!")
        return

    data = baca_kendaraan()

    data.append({
        'id': id_berikutnya(data),
        'username': username.strip(),
        'pemilik': pemilik,
        'merek': merek,
        'tipe': tipe,
        'jenis': jenis,
        'tahun': tahun,
        'nomor_polisi': nomor_polisi,
        'km': km,
        'km_ganti_terakhir': '',
        'tanggal_ganti_terakhir': '',
        'oli_terakhir': '',
        'interval_km': '',
        'interval_hari': '',
        'km_diperbarui': ''
    })

    simpan_kendaraan(data)
    print("\nData kendaraan berhasil disimpan!")


def lihat_kendaraan(username):
    print("\n=== DATA KENDARAAN SAYA ===")

    data = baca_kendaraan()
    ditemukan = False

    for kendaraan in data:
        if kendaraan['username'].strip().lower() == username.strip().lower():
            ditemukan = True

            print("\nID:", kendaraan['id'])
            print("Pemilik:", kendaraan['pemilik'])
            print("Merek:", kendaraan['merek'])
            print("Tipe:", kendaraan['tipe'])
            print("Jenis:", kendaraan['jenis'])
            print("Tahun:", kendaraan['tahun'])
            print("Nomor Polisi:", kendaraan['nomor_polisi'])
            print("Kilometer:", kendaraan['km'])

    if not ditemukan:
        print("Belum ada data kendaraan.")
