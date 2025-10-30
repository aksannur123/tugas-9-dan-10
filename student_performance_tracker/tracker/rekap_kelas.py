from .mahasiswa import Mahasiswa
from .penilaian import Penilaian
import csv, os

class RekapKelas:
    def __init__(self):
        self._data = {}

    def tambah_mahasiswa(self, nim, nama, hadir_persen=0):
        if str(nim) in self._data:
            raise ValueError("NIM sudah ada")
        m = Mahasiswa(nim, nama, hadir_persen)
        n = Penilaian()
        self._data[str(nim)] = {'mhs': m, 'nilai': n}

    def set_hadir(self, nim, hadir_persen):
        self._data[str(nim)]['mhs'].hadir_persen = hadir_persen

    def set_penilaian(self, nim, quiz=None, tugas=None, uts=None, uas=None):
        p = self._data[str(nim)]['nilai']
        if quiz is not None: p.quiz = quiz
        if tugas is not None: p.tugas = tugas
        if uts is not None: p.uts = uts
        if uas is not None: p.uas = uas

    def predikat(self, nilai):
        n = float(nilai)
        if n >= 85: return "A"
        if n >= 70: return "B"
        if n >= 60: return "C"
        if n >= 50: return "D"
        return "E"

    def rekap(self):
        hasil = []
        for nim, d in sorted(self._data.items()):
            m = d['mhs']; p = d['nilai']
            akhir = p.nilai_akhir()
            hasil.append({'nim':m.nim,'nama':m.nama,'hadir':m.hadir_persen,
                          'nilai_akhir':round(akhir,2),'predikat':self.predikat(akhir)})
        return hasil

    def load_from_csv(self, att=None, grd=None):
        if att and os.path.exists(att):
            with open(att) as f:
                r = csv.DictReader(f)
                for row in r:
                    self.tambah_mahasiswa(row['nim'],row['nama'],float(row['hadir_persen']))
        if grd and os.path.exists(grd):
            with open(grd) as f:
                r = csv.DictReader(f)
                for row in r:
                    nim=row['nim']
                    if nim in self._data:
                        self.set_penilaian(nim,row['quiz'],row['tugas'],row['uts'],row['uas'])
