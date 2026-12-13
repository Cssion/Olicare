from Utilitas.Helper_Data import (
    FILE_PENGGANTIAN, FIELD_PENGGANTIAN,
    baca_csv, simpan_csv, baca_kendaraan, simpan_kendaraan,
    id_berikutnya, ke_angka, ke_tanggal, kendaraan_milik, pilih_kendaraan
)


def catat_penggantian_oli(username):
    data = baca_kendaraan()
    kendaraan_dipilih = pilih_kendaraan(kendaraan_milik(data, username))
    if kendaraan_dipilih is None:
        return 
    tanggal_terakhir = ke_tanggal(kendaraan_dipilih['tanggal_ganti_terakhir'])    

    print("\n=== PENCATATAN PENGGANTIAN OLI ===")

    tanggal = input("Tanggal penggantian (YYYY-MM-DD): ").strip()
    if ke_tanggal(tanggal) is None or (tanggal_terakhir is not None and ke_tanggal(tanggal) <= tanggal_terakhir):
        print("tanggal tidak valid. periksa kembali tanggal pergantian oli")
        return

    kilometer = ke_angka(input("Kilometer saat penggantian: "))
    if kilometer is None:
        print("Kilometer harus berupa angka bulat positif.")
        return

    jenis_oli = input("Jenis oli yang digunakan: ").strip()
    if not jenis_oli:
        print("Jenis oli tidak boleh kosong.")
        return

    bengkel = input("Bengkel (boleh kosong): ").strip()

    harga = input("Biaya (angka saja, boleh kosong): ").strip()
    if harga != "" and ke_angka(harga) is None:
        print("Biaya harus berupa angka bulat.")
        return

    catatan = input("Catatan (boleh kosong): ").strip()

   
    if tanggal_terakhir is None or ke_tanggal(tanggal) >= tanggal_terakhir:
        kendaraan_dipilih['km_ganti_terakhir'] = str(kilometer)
        kendaraan_dipilih['tanggal_ganti_terakhir'] = tanggal
        kendaraan_dipilih['oli_terakhir'] = jenis_oli
        simpan_kendaraan(data)

    riwayat = baca_csv(FILE_PENGGANTIAN)
    riwayat.append({
        'id': id_berikutnya(riwayat),
        'id_kendaraan': kendaraan_dipilih['id'],
        'username': kendaraan_dipilih['username'],
        'tanggal': tanggal,
        'km': kilometer,
        'oli': jenis_oli,
        'bengkel': bengkel,
        'harga': harga,
        'catatan': catatan
    })
    simpan_csv(FILE_PENGGANTIAN, FIELD_PENGGANTIAN, riwayat)

    print("\nPenggantian oli berhasil dicatat!")
    print("Data penggantian terakhir berhasil diperbarui.")
