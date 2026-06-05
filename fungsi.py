def validasi_nilai(nilai):
    return nilai >= 0 and nilai <= 100


def hitung_nilai_akhir(tugas, uts, uas):
    return (0.3 * tugas) + (0.3 * uts) + (0.4 * uas)


def tentukan_kelulusan(nilai_akhir):
    if nilai_akhir >= 70:
        return "Lulus"
    else:
        return "Tidak Lulus"