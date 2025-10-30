"""app.py - CLI utama untuk Student Performance Tracker."""

import os
from tracker import RekapKelas, build_markdown_report, save_text

DATA_DIR = "data"
OUT_DIR = "out"
ATT_FILE = os.path.join(DATA_DIR, "attendance.csv")
GRD_FILE = os.path.join(DATA_DIR, "grades.csv")
OUT_FILE = os.path.join(OUT_DIR, "report.md")

def sample_data_if_missing():
    """Membuat data contoh jika belum ada."""
    import csv
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(ATT_FILE):
        with open(ATT_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["nim", "nama", "hadir_persen"])
            writer.writeheader()
            writer.writerows([
                {"nim": "230101001", "nama": "Ana", "hadir_persen": "92"},
                {"nim": "230101002", "nama": "Bimo", "hadir_persen": "60"},
                {"nim": "230101003", "nama": "Cici", "hadir_persen": "100"},
                {"nim": "230101004", "nama": "Dio", "hadir_persen": "70"},
            ])
    if not os.path.exists(GRD_FILE):
        with open(GRD_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["nim", "quiz", "tugas", "uts", "uas"])
            writer.writeheader()
            writer.writerows([
                {"nim": "230101001", "quiz": "90", "tugas": "88", "uts": "92", "uas": "88"},
                {"nim": "230101002", "quiz": "60", "tugas": "65", "uts": "58", "uas": "70"},
                {"nim": "230101003", "quiz": "95", "tugas": "94", "uts": "96", "uas": "93"},
                {"nim": "230101004", "quiz": "75", "tugas": "80", "uts": "78", "uas": "83"},
            ])

def print_menu():
    print("\n=== Student Performance Tracker ===")
    print("1) Muat data dari CSV")
    print("2) Tambah mahasiswa")
    print("3) Ubah presensi")
    print("4) Ubah nilai")
    print("5) Lihat rekap")
    print("6) Simpan laporan Markdown")
    print("7) Keluar")

def main():
    sample_data_if_missing()
    rk = RekapKelas()

    while True:
        print_menu()
        pilihan = input("Pilih menu (1–7): ").strip()

        if pilihan == "1":
            rk.load_from_csv(ATT_FILE, GRD_FILE)
            print("✅ Data berhasil dimuat dari CSV.")

        elif pilihan == "2":
            nim = input("Masukkan NIM: ").strip()
            nama = input("Masukkan nama: ").strip()
            hadir = float(input("Masukkan persentase hadir (0–100): ").strip() or 0)
            try:
                rk.tambah_mahasiswa(nim, nama, hadir)
                print(f"✅ Mahasiswa {nama} berhasil ditambahkan.")
            except ValueError as e:
                print("⚠️", e)

        elif pilihan == "3":
            nim = input("Masukkan NIM mahasiswa: ").strip()
            hadir = float(input("Masukkan persentase hadir baru: ").strip())
            try:
                rk.set_hadir(nim, hadir)
                print("✅ Presensi berhasil diperbarui.")
            except Exception as e:
                print("⚠️", e)

        elif pilihan == "4":
            nim = input("Masukkan NIM mahasiswa: ").strip()
            print("Masukkan nilai baru (kosongkan jika tidak ingin diubah):")
            quiz = input("Nilai Quiz: ").strip()
            tugas = input("Nilai Tugas: ").strip()
            uts = input("Nilai UTS: ").strip()
            uas = input("Nilai UAS: ").strip()
            kwargs = {}
            if quiz: kwargs["quiz"] = float(quiz)
            if tugas: kwargs["tugas"] = float(tugas)
            if uts: kwargs["uts"] = float(uts)
            if uas: kwargs["uas"] = float(uas)
            try:
                rk.set_penilaian(nim, **kwargs)
                print("✅ Nilai berhasil diperbarui.")
            except Exception as e:
                print("⚠️", e)

        elif pilihan == "5":
            data = rk.rekap()
            if not data:
                print("⚠️ Data kosong. Muat atau tambahkan mahasiswa dulu.")
            else:
                print("\n| NIM | Nama | Hadir (%) | Nilai Akhir | Predikat |")
                print("|---|---|---:|---:|:---:|")
                for r in data:
                    print(f"| {r['nim']} | {r['nama']} | {r['hadir']:.1f} | {r['nilai_akhir']:.2f} | {r['predikat']} |")

        elif pilihan == "6":
            data = rk.rekap()
            if not data:
                print("⚠️ Tidak ada data untuk disimpan.")
            else:
                md = build_markdown_report(data)
                save_text(OUT_FILE, md)
                print(f"✅ Laporan disimpan di: {OUT_FILE}")

        elif pilihan == "7":
            print("👋 Keluar dari program. Terima kasih.")
            break

        else:
            print("⚠️ Pilihan tidak valid. Coba lagi.")

if __name__ == "__main__":
    main()
