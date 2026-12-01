from datetime import date, timedelta

from Utilitas.Helper_Data import (
    FILE_PENGGANTIAN, DEFAULT_INTERVAL_KM, DEFAULT_INTERVAL_HARI,
    baca_csv, baca_kendaraan, ke_angka, ke_tanggal
)


def ambil_tanggal(catatan):
    return catatan["tanggal"]


def riwayat_ganti_oli(username):
    """
    Mengambil riwayat penggantian oli semua kendaraan milik pengguna.

    Hasilnya berupa list. Setiap isinya adalah dictionary dengan kunci:
        kendaraan   : data kendaraan
        riwayat     : list catatan penggantian oli (terbaru di urutan pertama)
        jumlah      : banyaknya penggantian
        total_biaya : jumlah semua biaya
        jadwal      : jadwal penggantian berikutnya (isi None kalau datanya kurang)
    """
    semua_kendaraan = baca_kendaraan()
    semua_catatan = baca_csv(FILE_PENGGANTIAN)
    hasil = []

    for kendaraan in semua_kendaraan:
        if kendaraan["username"] != username:
            continue

        riwayat = []
        for catatan in semua_catatan:
            if catatan["id_kendaraan"] == kendaraan["id"] and catatan["username"] == username:
                riwayat.append(catatan)

        riwayat.sort(key=ambil_tanggal, reverse=True)

        total_biaya = 0
        for catatan in riwayat:
            biaya = ke_angka(catatan["harga"])
            if biaya is not None:
                total_biaya += biaya

        jadwal = {
            "target_km": None,
            "sisa_km": None,
            "target_tanggal": None,
            "sisa_hari": None,
        }

        interval_km = ke_angka(kendaraan["interval_km"])
        if interval_km is None:
            interval_km = DEFAULT_INTERVAL_KM

        interval_hari = ke_angka(kendaraan["interval_hari"])
        if interval_hari is None:
            interval_hari = DEFAULT_INTERVAL_HARI

        km_sekarang = ke_angka(kendaraan["km"])

        if len(riwayat) > 0:
            km_terakhir = ke_angka(riwayat[0]["km"])
            tanggal_terakhir = ke_tanggal(riwayat[0]["tanggal"])
        else:
            km_terakhir = ke_angka(kendaraan["km_ganti_terakhir"])
            tanggal_terakhir = ke_tanggal(kendaraan["tanggal_ganti_terakhir"])

        if km_terakhir is not None:
            jadwal["target_km"] = km_terakhir + interval_km
            if km_sekarang is not None:
                jadwal["sisa_km"] = jadwal["target_km"] - km_sekarang

        if tanggal_terakhir is not None:
            jadwal["target_tanggal"] = tanggal_terakhir + timedelta(days=interval_hari)
            jadwal["sisa_hari"] = (jadwal["target_tanggal"] - date.today()).days

        hasil.append({
            "kendaraan": kendaraan,
            "riwayat": riwayat,
            "jumlah": len(riwayat),
            "total_biaya": total_biaya,
            "jadwal": jadwal,
        })

    return hasil
