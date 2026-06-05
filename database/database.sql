CREATE TABLE users (
    id_user INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    password VARCHAR(100) NOT NULL,
    role ENUM('admin', 'guru', 'siswa') NOT NULL
);

CREATE TABLE siswa (
    nis VARCHAR(20) PRIMARY KEY,
    nama_siswa VARCHAR(100) NOT NULL,
    kelas VARCHAR(20) NOT NULL
);

CREATE TABLE guru (
    id_guru VARCHAR(20) PRIMARY KEY,
    nama_guru VARCHAR(100) NOT NULL,
    mata_pelajaran VARCHAR(100) NOT NULL
);

CREATE TABLE nilai (
    id_nilai INT AUTO_INCREMENT PRIMARY KEY,
    nis VARCHAR(20),
    nilai_tugas DECIMAL(5,2),
    nilai_uts DECIMAL(5,2),
    nilai_uas DECIMAL(5,2),
    nilai_akhir DECIMAL(5,2),
    status VARCHAR(20),
    FOREIGN KEY (nis) REFERENCES siswa(nis)
);

INSERT INTO users (username, password, role)
VALUES
('admin', 'admin123', 'admin'),
('guru', 'guru123', 'guru'),
('siswa', 'siswa123', 'siswa');