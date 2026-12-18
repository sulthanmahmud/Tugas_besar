
import storage

TABEL = "metode_pembayaran"
# tabel lain yang memakai data ini: (tabel, kolom foreign key)
DIPAKAI_OLEH = [("transaksi", "id_metode_pembayaran")]


def semua():
    return storage.muat(TABEL)


def cari(id_):
    for baris in semua():
        if baris["id"] == id_:
            return baris
    return None


def nama(id_):
    baris = cari(id_)
    return baris["keterangan"] if baris else "-"


def validasi(data, id_=None):
    for b in semua():
        if b["id"] != id_ and b["keterangan"].lower() == data["keterangan"].lower():
            raise ValueError("Metode pembayaran sudah ada.")
    if not 0 <= data["beban_persen"] <= 100:
        raise ValueError("Beban persen harus antara 0 dan 100.")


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
