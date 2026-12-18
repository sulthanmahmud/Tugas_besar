"""Modul 6 - Hidangan.

File core: logika dan penyimpanan data modul."""
import storage
from modul.kategori_hidangan import core as kategori_hidangan_core

TABEL = "hidangan"
# tabel lain yang memakai data ini: (tabel, kolom foreign key)
DIPAKAI_OLEH = [("transaksi_detail", "id_hidangan")]


def semua():
    return storage.muat(TABEL)


def cari(id_):
    for baris in semua():
        if baris["id"] == id_:
            return baris
    return None


def nama(id_):
    baris = cari(id_)
    return baris["nama_hidangan"] if baris else "-"


def validasi(data, id_=None):
    if kategori_hidangan_core.cari(data["id_kategori"]) is None:
        raise ValueError("Kategori hidangan dengan ID tersebut tidak ditemukan.")
    for b in semua():
        if b["id"] != id_ and b["nama_hidangan"].lower() == data["nama_hidangan"].lower():
            raise ValueError("Nama hidangan sudah ada.")
    harga = data.get("harga_dasar")
    if harga is not None and harga <= 0:
        raise ValueError("Harga dasar harus lebih dari 0.")
    if data["active"] and harga is None:
        raise ValueError("Hidangan aktif harus memiliki harga dasar.")


def siapkan_tampilan(baris):
    return {**baris, "kategori": kategori_hidangan_core.nama(baris["id_kategori"])}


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


def daftar_aktif():
    """Hidangan yang boleh dijual: aktif dan punya harga dasar."""
    return [h for h in semua() if h["active"] and h["harga_dasar"] is not None]
