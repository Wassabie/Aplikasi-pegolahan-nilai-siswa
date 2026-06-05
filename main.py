from database import koneksi_database
from fungsi import validasi_nilai
from models import Siswa, Nilai


def login():
    db = koneksi_database()
    cursor = db.cursor()

    print("=== LOGIN SISTEM ===")
    username = input("Username: ")
    password = input("Password: ")

    query = "SELECT role FROM users WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()

    cursor.close()
    db.close()

    if result:
        role = result[0]
        print(f"\nLogin berhasil sebagai {role}")

        if role == "admin":
            menu_admin()
        elif role == "guru":
            menu_guru()
        elif role == "siswa":
            menu_siswa()
    else:
        print("Username atau password salah.")


def menu_admin():
    while True:
        print("\n=== MENU ADMIN ===")
        print("1. Tambah Data Siswa")
        print("2. Lihat Data Siswa")
        print("3. Hapus Data Siswa")
        print("4. Laporan Nilai")
        print("5. Logout")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah_siswa()
        elif pilih == "2":
            lihat_siswa()
        elif pilih == "3":
            hapus_siswa()
        elif pilih == "4":
            laporan_nilai()
        elif pilih == "5":
            print("Logout berhasil.")
            break
        else:
            print("Pilihan tidak valid.")


def menu_guru():
    while True:
        print("\n=== MENU GURU ===")
        print("1. Input Nilai Siswa")
        print("2. Lihat Rekap Nilai")
        print("3. Logout")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            input_nilai()
        elif pilih == "2":
            laporan_nilai()
        elif pilih == "3":
            print("Logout berhasil.")
            break
        else:
            print("Pilihan tidak valid.")


def menu_siswa():
    while True:
        print("\n=== MENU SISWA ===")
        print("1. Lihat Nilai Pribadi")
        print("2. Logout")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            lihat_nilai_pribadi()
        elif pilih == "2":
            print("Logout berhasil.")
            break
        else:
            print("Pilihan tidak valid.")


def tambah_siswa():
    db = koneksi_database()
    cursor = db.cursor()

    nis = input("Masukkan NIS: ")
    nama = input("Masukkan Nama Siswa: ")
    kelas = input("Masukkan Kelas: ")

    siswa = Siswa(nis, nama, kelas)

    try:
        query = "INSERT INTO siswa (nis, nama_siswa, kelas) VALUES (%s, %s, %s)"
        cursor.execute(query, (siswa.nis, siswa.nama, siswa.kelas))
        db.commit()
        print("Data siswa berhasil ditambahkan.")
    except Exception as e:
        print("Gagal menambahkan data siswa:", e)

    cursor.close()
    db.close()


def lihat_siswa():
    db = koneksi_database()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM siswa")
    data = cursor.fetchall()

    print("\n=== DATA SISWA ===")
    if len(data) == 0:
        print("Belum ada data siswa.")
    else:
        for row in data:
            print(f"NIS: {row[0]} | Nama: {row[1]} | Kelas: {row[2]}")

    cursor.close()
    db.close()


def hapus_siswa():
    db = koneksi_database()
    cursor = db.cursor()

    nis = input("Masukkan NIS yang ingin dihapus: ")

    try:
        query = "DELETE FROM siswa WHERE nis=%s"
        cursor.execute(query, (nis,))
        db.commit()

        if cursor.rowcount > 0:
            print("Data siswa berhasil dihapus.")
        else:
            print("Data siswa tidak ditemukan.")
    except Exception as e:
        print("Gagal menghapus data siswa:", e)

    cursor.close()
    db.close()


def input_nilai():
    db = koneksi_database()
    cursor = db.cursor()

    nis = input("Masukkan NIS siswa: ")

    try:
        tugas = float(input("Masukkan nilai tugas: "))
        uts = float(input("Masukkan nilai UTS: "))
        uas = float(input("Masukkan nilai UAS: "))
    except ValueError:
        print("Input nilai harus berupa angka.")
        return

    if not validasi_nilai(tugas) or not validasi_nilai(uts) or not validasi_nilai(uas):
        print("Nilai harus berada pada rentang 0 sampai 100.")
        return

    nilai = Nilai(tugas, uts, uas)
    nilai_akhir = nilai.hitung_akhir()
    status = nilai.status_kelulusan()

    try:
        query = """
        INSERT INTO nilai 
        (nis, nilai_tugas, nilai_uts, nilai_uas, nilai_akhir, status)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (nis, tugas, uts, uas, nilai_akhir, status))
        db.commit()

        print("Nilai berhasil disimpan.")
        print(f"Nilai Akhir: {nilai_akhir:.2f}")
        print("Status:", status)

    except Exception as e:
        print("Gagal menyimpan nilai:", e)

    cursor.close()
    db.close()


def laporan_nilai():
    db = koneksi_database()
    cursor = db.cursor()

    query = """
    SELECT siswa.nis, siswa.nama_siswa, siswa.kelas,
           nilai.nilai_tugas, nilai.nilai_uts, nilai.nilai_uas,
           nilai.nilai_akhir, nilai.status
    FROM siswa
    JOIN nilai ON siswa.nis = nilai.nis
    """

    cursor.execute(query)
    data = cursor.fetchall()

    print("\n=== LAPORAN NILAI SISWA ===")
    if len(data) == 0:
        print("Belum ada data nilai.")
    else:
        for row in data:
            print("--------------------------------")
            print("NIS         :", row[0])
            print("Nama        :", row[1])
            print("Kelas       :", row[2])
            print("Tugas       :", row[3])
            print("UTS         :", row[4])
            print("UAS         :", row[5])
            print("Nilai Akhir :", row[6])
            print("Status      :", row[7])

    cursor.close()
    db.close()


def lihat_nilai_pribadi():
    db = koneksi_database()
    cursor = db.cursor()

    nis = input("Masukkan NIS Anda: ")

    query = """
    SELECT siswa.nis, siswa.nama_siswa, siswa.kelas,
           nilai.nilai_tugas, nilai.nilai_uts, nilai.nilai_uas,
           nilai.nilai_akhir, nilai.status
    FROM siswa
    JOIN nilai ON siswa.nis = nilai.nis
    WHERE siswa.nis = %s
    """

    cursor.execute(query, (nis,))
    data = cursor.fetchall()

    print("\n=== NILAI PRIBADI ===")
    if len(data) == 0:
        print("Data nilai tidak ditemukan.")
    else:
        for row in data:
            print("NIS         :", row[0])
            print("Nama        :", row[1])
            print("Kelas       :", row[2])
            print("Tugas       :", row[3])
            print("UTS         :", row[4])
            print("UAS         :", row[5])
            print("Nilai Akhir :", row[6])
            print("Status      :", row[7])

    cursor.close()
    db.close()


if __name__ == "__main__":
    login()