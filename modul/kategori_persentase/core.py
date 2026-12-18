
import storage
from modul.kategori_perhitungan import core as kategori_perhitungan_core

TABEL = "kategori_persentase"
# tabel lain yang memakai data ini: (tabel, kolom foreign key)
DIPAKAI_OLEH = [("persentase_penyajian", "id_kategori_persentase")]


def semua():
    return storage.muat(TABEL)


def cari(id_):
    for baris in semua():
        if baris["id"] == id_:
            return baris
    return None


def nama(id_):
    baris = cari(id_)
    return baris["kategori"] if baris else "-"


def validasi(data, id_=None):
    if kategori_perhitungan_core.cari(data["id_kategori_perhitungan"]) is None:
        raise ValueError("Kategori perhitungan dengan ID tersebut tidak ditemukan.")
    for b in semua():
        if b["id"] != id_ and b["kategori"].lower() == data["kategori"].lower():
            raise ValueError("Kategori persentase sudah ada.")
    if not 0 <= data["persen"] <= 100:
        raise ValueError("Persen harus antara 0 dan 100.")


def siapkan_tampilan(baris):
    return {**baris, "perhitungan": kategori_perhitungan_core.nama(baris["id_kategori_perhitungan"])}


def tambah(data):
    validasi(data)
    daftar = semua()
    id_baru = max((b["id"] for b in daftar), default=0) + 1
    baris = {"id": id_baru, **data}
    daftar.append(baris)
    storage.simpan(TABEL, daftar)
    return baris


def ubah(id_, data):
    daftar = semua()
    for baris in daftar:
        if baris["id"] == id_:
            validasi({**baris, **data}, id_)
            baris.update(data)
            storage.simpan(TABEL, daftar)
            return baris
    raise ValueError(f"Data dengan ID {id_} tidak ditemukan.")


def hapus(id_):
    for tabel, kolom in DIPAKAI_OLEH:
        if any(b.get(kolom) == id_ for b in storage.muat(tabel)):
            raise ValueError(f"Data masih dipakai oleh tabel {tabel}, tidak dapat dihapus.")
    daftar = semua()
    baru = [b for b in daftar if b["id"] != id_]
    if len(baru) == len(daftar):
        raise ValueError(f"Data dengan ID {id_} tidak ditemukan.")
    storage.simpan(TABEL, baru)
