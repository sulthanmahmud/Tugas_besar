

import storage
from modul.kategori_penyajian import core as kategori_penyajian_core
from modul.kategori_persentase import core as kategori_persentase_core

TABEL = "persentase_penyajian"


def semua():
    return storage.muat(TABEL)


def cari(id_):
    for baris in semua():
        if baris["id"] == id_:
            return baris
    return None


def validasi(data, id_=None):
    if kategori_penyajian_core.cari(data["id_kategori_penyajian"]) is None:
        raise ValueError("Kategori penyajian dengan ID tersebut tidak ditemukan.")
    if kategori_persentase_core.cari(data["id_kategori_persentase"]) is None:
        raise ValueError("Kategori persentase dengan ID tersebut tidak ditemukan.")
    for b in semua():
        if (b["id"] != id_ and b["id_kategori_penyajian"] == data["id_kategori_penyajian"]
                and b["id_kategori_persentase"] == data["id_kategori_persentase"]):
            raise ValueError("Kombinasi penyajian dan persentase tersebut sudah ada.")


def siapkan_tampilan(baris):
    kp = kategori_persentase_core.cari(baris["id_kategori_persentase"])
    return {**baris,
            "penyajian": kategori_penyajian_core.nama(baris["id_kategori_penyajian"]),
            "persentase": kp["kategori"] if kp else "-",
            "persen": kp["persen"] if kp else None}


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
    daftar = semua()
    baru = [b for b in daftar if b["id"] != id_]
    if len(baru) == len(daftar):
        raise ValueError(f"Data dengan ID {id_} tidak ditemukan.")
    storage.simpan(TABEL, baru)


def jumlah_persen(id_penyajian, kode_perhitungan):
    """Jumlah persen semua kategori persentase milik suatu penyajian, untuk kode perhitungan tertentu."""
    total = 0
    for item in semua():
        if item["id_kategori_penyajian"] != id_penyajian:
            continue
        kp = kategori_persentase_core.cari(item["id_kategori_persentase"])
        if kp and kp["id_kategori_perhitungan"] in kode_perhitungan:
            total += kp["persen"]
    return total
