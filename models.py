from fungsi import hitung_nilai_akhir, tentukan_kelulusan

class Siswa:
    def __init__(self, nis, nama, kelas):
        self.nis = nis
        self.nama = nama
        self.kelas = kelas


class Guru:
    def __init__(self, id_guru, nama_guru, mata_pelajaran):
        self.id_guru = id_guru
        self.nama_guru = nama_guru
        self.mata_pelajaran = mata_pelajaran


class Nilai:
    def __init__(self, tugas, uts, uas):
        self.tugas = tugas
        self.uts = uts
        self.uas = uas

    def hitung_akhir(self):
        return hitung_nilai_akhir(self.tugas, self.uts, self.uas)

    def status_kelulusan(self):
        return tentukan_kelulusan(self.hitung_akhir())