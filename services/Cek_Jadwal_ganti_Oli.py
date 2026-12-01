from datetime import date

from Utilitas.Helper_Data import (
    DEFAULT_INTERVAL_KM, DEFAULT_INTERVAL_HARI, baca_kendaraan, garis,
    ke_angka, ke_tanggal, nama_kendaraan, kendaraan_milik, pilih_kendaraan
)

BATAS_KM_MENDEKATI = 500
BATAS_HARI_MENDEKATI = 30
BATAS_HARI_KM_LAMA = 14


def ambil(k, kolom):
    nilai = k.get(kolom, "")
    if nilai is None:
        return ""
    return str(nilai).strip()


def teks_sisa(nilai, satuan):
    if nilai is None:
        return "-"
    if nilai <= 0:
        return f"terlewat {abs(nilai)} {satuan}"
    return f"{nilai} {satuan} lagi"


def hitung_jadwal(k):
    """
    Mengembalikan (sisa_km, sisa_hari, status).
    sisa_km / sisa_hari bernilai None kalau datanya belum ada.
    """
    km = ke_angka(ambil(k, 'km'))
    km_ganti = ke_angka(ambil(k, 'km_ganti_terakhir'))
    tgl_ganti = ke_tanggal(ambil(k, 'tanggal_ganti_terakhir'))

    interval_km = ke_angka(ambil(k, 'interval_km'))
    if interval_km is None:
        interval_km = DEFAULT_INTERVAL_KM

    interval_hari = ke_angka(ambil(k, 'interval_hari'))
    if interval_hari is None:
        interval_hari = DEFAULT_INTERVAL_HARI

    sisa_km = None
    if km is not None and km_ganti is not None:
        sisa_km = km_ganti + interval_km - km

    sisa_hari = None
    if tgl_ganti is not None:
        hari_berlalu = (date.today() - tgl_ganti).days
        sisa_hari = interval_hari - hari_berlalu

    if sisa_km is None and sisa_hari is None:
        status = "DATA BELUM LENGKAP"
    elif (sisa_km is not None and sisa_km <= 0) or (sisa_hari is not None and sisa_hari <= 0):
        status = "SEGERA GANTI OLI"
    elif (sisa_km is not None and sisa_km <= BATAS_KM_MENDEKATI) or (sisa_hari is not None and sisa_hari <= BATAS_HARI_MENDEKATI):
        status = "MENDEKATI JADWAL"
    else:
        status = "AMAN"

    return sisa_km, sisa_hari, status


def pesan_pengingat(sisa_km, sisa_hari):
    """
    Mengembalikan LIST kalimat pengingat (H-1, H-3, sisa sebulan, dst).
    List kosong kalau jadwal ganti oli masih lama.
    """
    pesan = []

    if sisa_hari is not None:
        if sisa_hari < 0:
            pesan.append(f"Jadwal ganti oli sudah TERLEWAT {abs(sisa_hari)} hari!")
        elif sisa_hari == 0:
            pesan.append("HARI INI waktunya ganti oli!")
        elif sisa_hari == 1:
            pesan.append("H-1 ganti oli! Besok waktunya ganti oli.")
        elif sisa_hari <= 3:
            pesan.append(f"H-{sisa_hari} ganti oli, tinggal {sisa_hari} hari lagi.")
        elif sisa_hari <= 7:
            pesan.append(f"Tinggal {sisa_hari} hari lagi, kurang dari seminggu menuju ganti oli.")
        elif sisa_hari <= 30:
            pesan.append(f"Sisa {sisa_hari} hari lagi, kurang dari sebulan menuju ganti oli.")

    if sisa_km is not None:
        if sisa_km < 0:
            pesan.append(f"Kilometer sudah melewati jadwal ganti oli sejauh {abs(sisa_km)} km!")
        elif sisa_km == 0:
            pesan.append("Kilometer tepat di jadwal ganti oli!")
        elif sisa_km <= 100:
            pesan.append(f"Tinggal {sisa_km} km lagi menuju ganti oli, segera ke bengkel.")
        elif sisa_km <= BATAS_KM_MENDEKATI:
            pesan.append(f"Sisa {sisa_km} km lagi menuju ganti oli.")

    return pesan


def cek_jadwal_saya(username):
    print("\n=== CEK JADWAL GANTI OLI ===")

    data = baca_kendaraan()
    kendaraan = pilih_kendaraan(kendaraan_milik(data, username))
    if kendaraan is None:
        return

    sisa_km, sisa_hari, status = hitung_jadwal(kendaraan)

    km = ke_angka(ambil(kendaraan, 'km'))
    oli = ambil(kendaraan, 'oli_terakhir')
    if oli == "":
        oli = "-"

    print(f"\nKendaraan            : {nama_kendaraan(kendaraan)}")
    print("Kilometer sekarang   :", "-" if km is None else f"{km} km")
    print("Oli terakhir         :", oli)
    print("Sisa kilometer       :", teks_sisa(sisa_km, "km"))
    print("Sisa waktu           :", teks_sisa(sisa_hari, "hari"))
    print("STATUS               :", status)

    if status == "DATA BELUM LENGKAP":
        print("\nCatat dulu penggantian oli terakhir di menu Catat Ganti Oli.")
    else:
        pesan = pesan_pengingat(sisa_km, sisa_hari)
        if len(pesan) > 0:
            print("\n!!! PENGINGAT !!!")
            for p in pesan:
                print("-", p)

    tgl_km = ke_tanggal(ambil(kendaraan, 'km_diperbarui'))
    if tgl_km is None:
        print("\nKilometer belum pernah diperbarui di menu Pencatatan Kilometer.")
    else:
        lalu = (date.today() - tgl_km).days
        print(f"\nKilometer terakhir diperbarui: {tgl_km} ({lalu} hari lalu)")
        if lalu > BATAS_HARI_KM_LAMA:
            print("Sudah lama, perbarui dulu di menu Pencatatan Kilometer supaya hasilnya akurat.")


def tampilkan_pengingat(username):
    """
    Menampilkan pengingat ganti oli untuk SEMUA kendaraan milik user.
    Tidak menampilkan apa-apa kalau semua kendaraan masih aman.
    Bisa dipanggil dari Menu_User tepat setelah login.
    """
    data = baca_kendaraan()
    ada_pengingat = False

    for k in kendaraan_milik(data, username):
        sisa_km, sisa_hari, status = hitung_jadwal(k)
        pesan = pesan_pengingat(sisa_km, sisa_hari)

        if len(pesan) > 0:
            if not ada_pengingat:
                print("\n=== PENGINGAT GANTI OLI ===")
                ada_pengingat = True
            print(f"{nama_kendaraan(k)}:")
            for p in pesan:
                print("  -", p)

    if not ada_pengingat:
        print("\nTidak ada pengingat ganti oli. Semua kendaraan masih aman.")


def tampilkan_tabel(daftar):
    garis(78)
    print(f"{'Username':<10}{'Kendaraan':<28}{'Sisa Km':>16}{'Sisa Hari':>16}  Status")
    garis(78)
    for k in daftar:
        sisa_km, sisa_hari, status = hitung_jadwal(k)
        kendaraan = nama_kendaraan(k)[:27]
        teks_km = teks_sisa(sisa_km, "km")
        teks_hari = teks_sisa(sisa_hari, "hari")
        print(f"{k['username']:<10}{kendaraan:<28}{teks_km:>16}{teks_hari:>16}  {status}")
    garis(78)


def cek_semua_jadwal():
    print("\n=== JADWAL GANTI OLI SEMUA KENDARAAN ===")

    data = baca_kendaraan()
    if len(data) == 0:
        print("Belum ada data kendaraan.")
        return

    tampilkan_tabel(data)


def cek_perlu_perhatian():
    print("\n=== KENDARAAN YANG PERLU PERHATIAN ===")

    data = baca_kendaraan()
    perlu = []
    for k in data:
        sisa_km, sisa_hari, status = hitung_jadwal(k)
        if status in ("SEGERA GANTI OLI", "MENDEKATI JADWAL"):
            perlu.append(k)

    if len(perlu) == 0:
        print("Tidak ada kendaraan yang mendekati jadwal ganti oli.")
        return

    tampilkan_tabel(perlu)


def menu_jadwal_oli(username, role):
    """
    username : username yang sedang login
    role     : "admin" atau "user"
    """
    role = str(role).strip().lower()

    if role not in ("admin", "user"):
        print("Role tidak dikenali, akses ditolak.")
        return

    while True:
        print("\n=== MENU JADWAL GANTI OLI ===")

        if role == "admin":
            print("1. Lihat jadwal semua kendaraan")
            print("2. Lihat kendaraan yang perlu perhatian")
            print("0. Kembali")
            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                cek_semua_jadwal()
            elif pilihan == "2":
                cek_perlu_perhatian()
            elif pilihan == "0":
                break
            else:
                print("Pilihan tidak valid!")

        else:  # role user
            print("1. Cek jadwal ganti oli")
            print("2. Lihat pengingat semua kendaraan saya")
            print("0. Kembali")
            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                cek_jadwal_saya(username)
            elif pilihan == "2":
                tampilkan_pengingat(username)
            elif pilihan == "0":
                break
            else:
                print("Pilihan tidak valid!")
