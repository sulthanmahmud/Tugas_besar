
import storage

TABEL = "kategori_hidangan"
# tabel lain yang memakai data ini: (tabel, kolom foreign key)
DIPAKAI_OLEH = [("hidangan", "id_kategori")]


def semua():
    return storage.muat(TABEL)


def cari(id_):
    for baris in semua():
        if baris["id"] == id_:
            return baris
    return None


def nama(id_):
    baris = cari(id_)
    return baris["nama_kategori"] if baris else "-"


def validasi(data, id_=None):
    for b in semua():
        if b["id"] != id_ and b["nama_kategori"].lower() == data["nama_kategori"].lower():
            raise ValueError("Nama kategori sudah ada.")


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
