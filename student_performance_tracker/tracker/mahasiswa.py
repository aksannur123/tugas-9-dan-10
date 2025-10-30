class Mahasiswa:
    def __init__(self, nim, nama, hadir_persen=0):
        self.nim = str(nim)
        self.nama = nama
        self._hadir_persen = None
        self.hadir_persen = hadir_persen

    @property
    def hadir_persen(self):
        return self._hadir_persen

    @hadir_persen.setter
    def hadir_persen(self, value):
        v = float(value)
        if v < 0 or v > 100:
            raise ValueError("hadir_persen harus 0-100")
        self._hadir_persen = v

    def info(self):
        return f"{self.nim} - {self.nama} (Hadir: {self.hadir_persen}%)"
