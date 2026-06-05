import tkinter as tk
from tkinter import ttk, messagebox
from database import koneksi_database
from fungsi import validasi_nilai
from models import Siswa, Nilai
import csv
from tkinter import filedialog


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Pengolahan Nilai Siswa")
        self.root.geometry("1100x650")
        self.root.configure(bg="#f4f6f9")

        self.login_page()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def login_page(self):
        self.clear_window()

        frame = tk.Frame(self.root, bg="white", padx=40, pady=40)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="Login Sistem", font=("Arial", 24, "bold"), bg="white").pack(pady=10)
        tk.Label(frame, text="Aplikasi Pengolahan Nilai Siswa", bg="white", fg="gray").pack(pady=5)

        tk.Label(frame, text="Username", bg="white").pack(anchor="w", pady=(20, 5))
        self.username_entry = tk.Entry(frame, width=35, font=("Arial", 12))
        self.username_entry.pack()

        tk.Label(frame, text="Password", bg="white").pack(anchor="w", pady=(15, 5))
        self.password_entry = tk.Entry(frame, width=35, font=("Arial", 12), show="*")
        self.password_entry.pack()

        tk.Button(
            frame,
            text="Login",
            bg="#2563eb",
            fg="white",
            width=30,
            font=("Arial", 11, "bold"),
            command=self.login
        ).pack(pady=25)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        db = koneksi_database()
        cursor = db.cursor()

        query = "SELECT role FROM users WHERE username=%s AND password=%s"
        cursor.execute(query, (username, password))
        result = cursor.fetchone()

        cursor.close()
        db.close()

        if result:
            role = result[0]
            self.dashboard(role)
        else:
            messagebox.showerror("Login Gagal", "Username atau password salah.")

    def dashboard(self, role):
        self.clear_window()
        self.role = role

        sidebar = tk.Frame(self.root, bg="#1e293b", width=220)
        sidebar.pack(side="left", fill="y")

        content = tk.Frame(self.root, bg="#f4f6f9")
        content.pack(side="right", fill="both", expand=True)

        self.content = content

        tk.Label(
            sidebar,
            text="Nilai Siswa",
            bg="#1e293b",
            fg="white",
            font=("Arial", 18, "bold")
        ).pack(pady=30)

        tk.Label(
            sidebar,
            text=f"Role: {role.upper()}",
            bg="#1e293b",
            fg="#cbd5e1",
            font=("Arial", 11)
        ).pack(pady=5)

        if role == "admin":
            self.sidebar_button(sidebar, "Data Siswa", self.page_siswa)
            self.sidebar_button(sidebar, "Data Guru", self.page_guru)
            self.sidebar_button(sidebar, "Input Nilai", self.page_nilai)
            self.sidebar_button(sidebar, "Laporan Nilai", self.page_laporan)

        elif role == "guru":
            self.sidebar_button(sidebar, "Data Siswa", self.page_siswa)
            self.sidebar_button(sidebar, "Input Nilai", self.page_nilai)
            self.sidebar_button(sidebar, "Laporan Nilai", self.page_laporan)

        elif role == "siswa":
            self.sidebar_button(sidebar, "Lihat Nilai", self.page_nilai_pribadi)

        self.sidebar_button(sidebar, "Logout", self.login_page)

        if role == "admin":
            self.page_siswa()
        elif role == "guru":
            self.page_siswa()
        else:
            self.page_nilai_pribadi()

    def sidebar_button(self, parent, text, command):
        tk.Button(
            parent,
            text=text,
            bg="#334155",
            fg="white",
            activebackground="#475569",
            activeforeground="white",
            relief="flat",
            width=20,
            height=2,
            command=command
        ).pack(pady=6)

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def title(self, text):
        tk.Label(
            self.content,
            text=text,
            bg="#f4f6f9",
            fg="#111827",
            font=("Arial", 22, "bold")
        ).pack(anchor="w", padx=30, pady=(25, 10))

    # =========================
    # PAGE DATA GURU
    # =========================
    
    def page_guru(self):
        self.clear_content()
        self.title("Data Guru")

        table_frame = tk.Frame(self.content, bg="white")
        table_frame.pack(fill="both", expand=True, padx=30, pady=10)

        columns = ("id_guru", "nama_guru", "mapel")

        table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        table.heading("id_guru", text="ID Guru")
        table.heading("nama_guru", text="Nama Guru")
        table.heading("mapel", text="Mata Pelajaran")

        table.column("id_guru", width=120)
        table.column("nama_guru", width=250)
        table.column("mapel", width=200)

        table.pack(fill="both", expand=True)

        db = koneksi_database()
        cursor = db.cursor()

        cursor.execute("""
            SELECT id_guru,
                nama_guru,
                mata_pelajaran
            FROM guru
        """)

        data = cursor.fetchall()

        for item in data:
            table.insert("", "end", values=item)

        cursor.close()
        db.close()
    
    def page_guru(self):
        self.clear_content()
        self.title("Data Guru")

        form = tk.Frame(self.content, bg="white", padx=20, pady=20)
        form.pack(fill="x", padx=30, pady=10)

        tk.Label(form, text="ID Guru", bg="white").grid(row=0, column=0, sticky="w")
        tk.Label(form, text="Nama Guru", bg="white").grid(row=0, column=1, sticky="w")
        tk.Label(form, text="Mata Pelajaran", bg="white").grid(row=0, column=2, sticky="w")

        self.id_guru_entry = tk.Entry(form, width=25)
        self.nama_guru_entry = tk.Entry(form, width=30)
        self.mapel_entry = tk.Entry(form, width=25)

        self.id_guru_entry.grid(row=1, column=0, padx=5, pady=8)
        self.nama_guru_entry.grid(row=1, column=1, padx=5, pady=8)
        self.mapel_entry.grid(row=1, column=2, padx=5, pady=8)

        tk.Button(form, text="Tambah", bg="#16a34a", fg="white", command=self.tambah_guru).grid(row=1, column=3, padx=5)
        tk.Button(form, text="Update", bg="#2563eb", fg="white", command=self.update_guru).grid(row=1, column=4, padx=5)
        tk.Button(form, text="Hapus", bg="#dc2626", fg="white", command=self.hapus_guru).grid(row=1, column=5, padx=5)
        tk.Button(form, text="Reset", bg="#64748b", fg="white", command=self.reset_form_guru).grid(row=1, column=6, padx=5)

        table_frame = tk.Frame(self.content, bg="white")
        table_frame.pack(fill="both", expand=True, padx=30, pady=10)

        columns = ("id_guru", "nama_guru", "mata_pelajaran")
        self.table_guru = ttk.Treeview(table_frame, columns=columns, show="headings")

        self.table_guru.heading("id_guru", text="ID Guru")
        self.table_guru.heading("nama_guru", text="Nama Guru")
        self.table_guru.heading("mata_pelajaran", text="Mata Pelajaran")

        self.table_guru.column("id_guru", width=120)
        self.table_guru.column("nama_guru", width=250)
        self.table_guru.column("mata_pelajaran", width=200)

        self.table_guru.pack(fill="both", expand=True)
        self.table_guru.bind("<ButtonRelease-1>", self.select_guru)

        self.load_guru()
    
    def tambah_guru(self):
        id_guru = self.id_guru_entry.get()
        nama_guru = self.nama_guru_entry.get()
        mata_pelajaran = self.mapel_entry.get()

        if id_guru == "" or nama_guru == "" or mata_pelajaran == "":
            messagebox.showwarning("Peringatan", "Semua field harus diisi.")
            return

        try:
            db = koneksi_database()
            cursor = db.cursor()

            cursor.execute(
                "INSERT INTO guru (id_guru, nama_guru, mata_pelajaran) VALUES (%s, %s, %s)",
                (id_guru, nama_guru, mata_pelajaran)
            )

            db.commit()
            cursor.close()
            db.close()

            messagebox.showinfo("Berhasil", "Data guru berhasil ditambahkan.")
            self.reset_form_guru()
            self.load_guru()

        except Exception as e:
            messagebox.showerror("Error", str(e))


    def load_guru(self):
        for row in self.table_guru.get_children():
            self.table_guru.delete(row)

        db = koneksi_database()
        cursor = db.cursor()

        cursor.execute("SELECT id_guru, nama_guru, mata_pelajaran FROM guru")
        data = cursor.fetchall()

        for item in data:
            self.table_guru.insert("", "end", values=item)

        cursor.close()
        db.close()


    def select_guru(self, event):
        selected = self.table_guru.focus()

        if selected:
            values = self.table_guru.item(selected, "values")

            self.id_guru_entry.delete(0, tk.END)
            self.nama_guru_entry.delete(0, tk.END)
            self.mapel_entry.delete(0, tk.END)

            self.id_guru_entry.insert(0, values[0])
            self.nama_guru_entry.insert(0, values[1])
            self.mapel_entry.insert(0, values[2])


    def update_guru(self):
        id_guru = self.id_guru_entry.get()
        nama_guru = self.nama_guru_entry.get()
        mata_pelajaran = self.mapel_entry.get()

        if id_guru == "":
            messagebox.showwarning("Peringatan", "Pilih data guru terlebih dahulu.")
            return

        try:
            db = koneksi_database()
            cursor = db.cursor()

            cursor.execute(
                "UPDATE guru SET nama_guru=%s, mata_pelajaran=%s WHERE id_guru=%s",
                (nama_guru, mata_pelajaran, id_guru)
            )

            db.commit()
            cursor.close()
            db.close()

            messagebox.showinfo("Berhasil", "Data guru berhasil diupdate.")
            self.reset_form_guru()
            self.load_guru()

        except Exception as e:
            messagebox.showerror("Error", str(e))


    def hapus_guru(self):
        id_guru = self.id_guru_entry.get()

        if id_guru == "":
            messagebox.showwarning("Peringatan", "Pilih data guru terlebih dahulu.")
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            "Yakin ingin menghapus data guru ini?"
        )

        if not konfirmasi:
            return

        try:
            db = koneksi_database()
            cursor = db.cursor()

            cursor.execute("DELETE FROM guru WHERE id_guru=%s", (id_guru,))

            db.commit()
            cursor.close()
            db.close()

            messagebox.showinfo("Berhasil", "Data guru berhasil dihapus.")
            self.reset_form_guru()
            self.load_guru()

        except Exception as e:
            messagebox.showerror("Error", str(e))


    def reset_form_guru(self):
        self.id_guru_entry.delete(0, tk.END)
        self.nama_guru_entry.delete(0, tk.END)
        self.mapel_entry.delete(0, tk.END)

    # =========================
    # PAGE DATA SISWA
    # =========================

    def page_siswa(self):
        self.clear_content()
        self.title("Data Siswa")

        form = tk.Frame(self.content, bg="white", padx=20, pady=20)
        form.pack(fill="x", padx=30, pady=10)

        tk.Label(form, text="NIS", bg="white").grid(row=0, column=0, sticky="w")
        tk.Label(form, text="Nama Siswa", bg="white").grid(row=0, column=1, sticky="w")
        tk.Label(form, text="Kelas", bg="white").grid(row=0, column=2, sticky="w")

        self.nis_entry = tk.Entry(form, width=25)
        self.nama_entry = tk.Entry(form, width=30)
        self.kelas_entry = tk.Entry(form, width=20)

        self.nis_entry.grid(row=1, column=0, padx=5, pady=8)
        self.nama_entry.grid(row=1, column=1, padx=5, pady=8)
        self.kelas_entry.grid(row=1, column=2, padx=5, pady=8)

        if self.role == "admin":
            tk.Button(form, text="Tambah", bg="#16a34a", fg="white", command=self.tambah_siswa).grid(row=1, column=3, padx=5)
            tk.Button(form, text="Update", bg="#2563eb", fg="white", command=self.update_siswa).grid(row=1, column=4, padx=5)
            tk.Button(form, text="Hapus", bg="#dc2626", fg="white", command=self.hapus_siswa).grid(row=1, column=5, padx=5)
            tk.Button(form, text="Reset", bg="#64748b", fg="white", command=self.reset_form_siswa).grid(row=1, column=6, padx=5)
        else:
            self.nis_entry.config(state="disabled")
            self.nama_entry.config(state="disabled")
            self.kelas_entry.config(state="disabled")

        table_frame = tk.Frame(self.content, bg="white")
        table_frame.pack(fill="both", expand=True, padx=30, pady=10)

        columns = ("nis", "nama", "kelas")
        self.table_siswa = ttk.Treeview(table_frame, columns=columns, show="headings")

        self.table_siswa.heading("nis", text="NIS")
        self.table_siswa.heading("nama", text="Nama Siswa")
        self.table_siswa.heading("kelas", text="Kelas")

        self.table_siswa.pack(fill="both", expand=True)
        self.table_siswa.bind("<ButtonRelease-1>", self.select_siswa)

        self.load_siswa()

    def tambah_siswa(self):
        nis = self.nis_entry.get()
        nama = self.nama_entry.get()
        kelas = self.kelas_entry.get()

        if nis == "" or nama == "" or kelas == "":
            messagebox.showwarning("Peringatan", "Semua field harus diisi.")
            return

        siswa = Siswa(nis, nama, kelas)

        try:
            db = koneksi_database()
            cursor = db.cursor()
            cursor.execute(
                "INSERT INTO siswa (nis, nama_siswa, kelas) VALUES (%s, %s, %s)",
                (siswa.nis, siswa.nama, siswa.kelas)
            )
            db.commit()
            cursor.close()
            db.close()

            messagebox.showinfo("Berhasil", "Data siswa berhasil ditambahkan.")
            self.reset_form_siswa()
            self.load_siswa()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def load_siswa(self):
        for row in self.table_siswa.get_children():
            self.table_siswa.delete(row)

        db = koneksi_database()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM siswa")
        data = cursor.fetchall()

        for item in data:
            self.table_siswa.insert("", "end", values=item)

        cursor.close()
        db.close()

    def select_siswa(self, event):
        if self.role != "admin":
            return
        selected = self.table_siswa.focus()
        if selected:
            values = self.table_siswa.item(selected, "values")

            self.nis_entry.delete(0, tk.END)
            self.nama_entry.delete(0, tk.END)
            self.kelas_entry.delete(0, tk.END)

            self.nis_entry.insert(0, values[0])
            self.nama_entry.insert(0, values[1])
            self.kelas_entry.insert(0, values[2])

    def update_siswa(self):
        nis = self.nis_entry.get()
        nama = self.nama_entry.get()
        kelas = self.kelas_entry.get()

        try:
            db = koneksi_database()
            cursor = db.cursor()
            cursor.execute(
                "UPDATE siswa SET nama_siswa=%s, kelas=%s WHERE nis=%s",
                (nama, kelas, nis)
            )
            db.commit()
            cursor.close()
            db.close()

            messagebox.showinfo("Berhasil", "Data siswa berhasil diupdate.")
            self.reset_form_siswa()
            self.load_siswa()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def hapus_siswa(self):
        nis = self.nis_entry.get()

        if nis == "":
            messagebox.showwarning("Peringatan", "Pilih data siswa terlebih dahulu.")
            return
        
        konfirmasi = messagebox.askyesno(
        "Konfirmasi",
        "Data nilai siswa ini juga akan dihapus. Lanjutkan?"
        )

        if not konfirmasi:
            return
        
        try:
            db = koneksi_database()
            cursor = db.cursor()
            
            cursor.execute("DELETE FROM nilai WHERE nis=%s", (nis,))

            cursor.execute("DELETE FROM siswa WHERE nis=%s", (nis,))
            db.commit()
            cursor.close()
            db.close()

            messagebox.showinfo("Berhasil", "Data siswa berhasil dihapus.")
            self.reset_form_siswa()
            self.load_siswa()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def reset_form_siswa(self):
        self.nis_entry.delete(0, tk.END)
        self.nama_entry.delete(0, tk.END)
        self.kelas_entry.delete(0, tk.END)

    # =========================
    # PAGE INPUT NILAI
    # =========================

    def page_nilai(self):
        self.clear_content()
        self.title("Input Nilai Siswa")

        form = tk.Frame(self.content, bg="white", padx=20, pady=20)
        form.pack(fill="x", padx=30, pady=10)

        labels = ["NIS", "Nilai Tugas", "Nilai UTS", "Nilai UAS"]
        self.nilai_entries = {}

        for i, label in enumerate(labels):
            tk.Label(form, text=label, bg="white").grid(row=0, column=i, sticky="w")
            entry = tk.Entry(form, width=20)
            entry.grid(row=1, column=i, padx=5, pady=8)
            self.nilai_entries[label] = entry

        tk.Button(
            form,
            text="Simpan Nilai",
            bg="#2563eb",
            fg="white",
            command=self.simpan_nilai
        ).grid(row=1, column=4, padx=10)

    def simpan_nilai(self):
        try:
            nis = self.nilai_entries["NIS"].get()
            tugas = float(self.nilai_entries["Nilai Tugas"].get())
            uts = float(self.nilai_entries["Nilai UTS"].get())
            uas = float(self.nilai_entries["Nilai UAS"].get())

            if not validasi_nilai(tugas) or not validasi_nilai(uts) or not validasi_nilai(uas):
                messagebox.showwarning("Peringatan", "Nilai harus 0 sampai 100.")
                return

            nilai = Nilai(tugas, uts, uas)
            nilai_akhir = nilai.hitung_akhir()
            status = nilai.status_kelulusan()

            db = koneksi_database()
            cursor = db.cursor()

            cursor.execute(
                """
                INSERT INTO nilai 
                (nis, nilai_tugas, nilai_uts, nilai_uas, nilai_akhir, status)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (nis, tugas, uts, uas, nilai_akhir, status)
            )

            db.commit()
            cursor.close()
            db.close()

            messagebox.showinfo(
                "Berhasil",
                f"Nilai berhasil disimpan.\nNilai Akhir: {nilai_akhir:.2f}\nStatus: {status}"
            )

            for entry in self.nilai_entries.values():
                entry.delete(0, tk.END)

        except ValueError:
            messagebox.showerror("Error", "Nilai harus berupa angka.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # =========================
    # PAGE LAPORAN
    # =========================

    def page_laporan(self):
        self.clear_content()
        self.title("Laporan Nilai Siswa")

        table_frame = tk.Frame(self.content, bg="white")
        table_frame.pack(fill="both", expand=True, padx=30, pady=10)

        columns = ("nis", "nama", "kelas", "tugas", "uts", "uas", "akhir", "status")
        table = ttk.Treeview(table_frame, columns=columns, show="headings")

        headings = {
            "nis": "NIS",
            "nama": "Nama",
            "kelas": "Kelas",
            "tugas": "Tugas",
            "uts": "UTS",
            "uas": "UAS",
            "akhir": "Nilai Akhir",
            "status": "Status"
        }

        for col, text in headings.items():
            table.heading(col, text=text)
            table.column(col, width=120)
        
        tk.Button(
            self.content,
            text="Unduh Laporan CSV",
            bg="#16a34a",
            fg="white",
            command=self.unduh_laporan_csv
        ).pack(anchor="e", padx=30, pady=5)

        table.pack(fill="both", expand=True)

        db = koneksi_database()
        cursor = db.cursor()

        cursor.execute(
            """
            SELECT siswa.nis, siswa.nama_siswa, siswa.kelas,
                   nilai.nilai_tugas, nilai.nilai_uts, nilai.nilai_uas,
                   nilai.nilai_akhir, nilai.status
            FROM siswa
            JOIN nilai ON siswa.nis = nilai.nis
            """
        )

        data = cursor.fetchall()

        for item in data:
            table.insert("", "end", values=item)

        cursor.close()
        db.close()
    def unduh_laporan_csv(self):
        try:
            db = koneksi_database()
            cursor = db.cursor()

            cursor.execute(
                """
                SELECT siswa.nis, siswa.nama_siswa, siswa.kelas,
                    nilai.nilai_tugas, nilai.nilai_uts, nilai.nilai_uas,
                    nilai.nilai_akhir, nilai.status
                FROM siswa
                JOIN nilai ON siswa.nis = nilai.nis
                """
            )

            data = cursor.fetchall()

            cursor.close()
            db.close()

            if len(data) == 0:
                messagebox.showwarning("Peringatan", "Belum ada data nilai untuk diunduh.")
                return

            file_path = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV File", "*.csv")],
                title="Simpan Laporan Nilai"
            )

            if file_path:
                with open(file_path, mode="w", newline="", encoding="utf-8") as file:
                    writer = csv.writer(file)

                    writer.writerow([
                        "NIS",
                        "Nama Siswa",
                        "Kelas",
                        "Nilai Tugas",
                        "Nilai UTS",
                        "Nilai UAS",
                        "Nilai Akhir",
                        "Status"
                    ])

                    writer.writerows(data)

                messagebox.showinfo("Berhasil", "Laporan nilai berhasil diunduh.")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # =========================
    # PAGE NILAI PRIBADI
    # =========================

    def page_nilai_pribadi(self):
        self.clear_content()
        self.title("Lihat Nilai Pribadi")

        form = tk.Frame(self.content, bg="white", padx=20, pady=20)
        form.pack(fill="x", padx=30, pady=10)

        tk.Label(form, text="Masukkan NIS", bg="white").grid(row=0, column=0, sticky="w")
        self.search_nis = tk.Entry(form, width=30)
        self.search_nis.grid(row=1, column=0, padx=5, pady=8)

        tk.Button(
            form,
            text="Cari Nilai",
            bg="#2563eb",
            fg="white",
            command=self.cari_nilai_pribadi
        ).grid(row=1, column=1, padx=10)

        self.result_frame = tk.Frame(self.content, bg="white", padx=20, pady=20)
        self.result_frame.pack(fill="x", padx=30, pady=10)

    def cari_nilai_pribadi(self):
        for widget in self.result_frame.winfo_children():
            widget.destroy()

        nis = self.search_nis.get()

        db = koneksi_database()
        cursor = db.cursor()

        cursor.execute(
            """
            SELECT siswa.nis, siswa.nama_siswa, siswa.kelas,
                   nilai.nilai_tugas, nilai.nilai_uts, nilai.nilai_uas,
                   nilai.nilai_akhir, nilai.status
            FROM siswa
            JOIN nilai ON siswa.nis = nilai.nis
            WHERE siswa.nis = %s
            """,
            (nis,)
        )

        data = cursor.fetchone()

        cursor.close()
        db.close()

        if data:
            hasil = f"""
NIS          : {data[0]}
Nama         : {data[1]}
Kelas        : {data[2]}
Nilai Tugas  : {data[3]}
Nilai UTS    : {data[4]}
Nilai UAS    : {data[5]}
Nilai Akhir  : {data[6]}
Status       : {data[7]}
"""
            tk.Label(
                self.result_frame,
                text=hasil,
                bg="white",
                fg="#111827",
                font=("Arial", 12),
                justify="left"
            ).pack(anchor="w")
        else:
            tk.Label(
                self.result_frame,
                text="Data nilai tidak ditemukan.",
                bg="white",
                fg="red",
                font=("Arial", 12, "bold")
            ).pack(anchor="w")


root = tk.Tk()
app = App(root)
root.mainloop()