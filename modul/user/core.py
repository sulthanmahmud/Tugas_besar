"""Modul 8 - User. Password disimpan sebagai hash SHA-256.

File core: logika dan penyimpanan data modul."""
import hashlib
import storage
from modul.role import core as role_core

TABEL = "user"
# tabel lain yang memakai data ini: (tabel, kolom foreign key)
DIPAKAI_OLEH = [("transaksi", "id_user")]


def hash_password(teks):
    return hashlib.sha256(teks.encode("utf-8")).hexdigest()


def semua():
    return storage.muat(TABEL)


def cari(id_):
    for baris in semua():
        if baris["id"] == id_:
            return baris
    return None


def nama(id_):
    baris = cari(id_)
    return baris["nama"] if baris else "-"


def validasi(data, id_=None):
    if role_core.cari(data["id_role"]) is None:
        raise ValueError("Role dengan ID tersebut tidak ditemukan.")
    for b in semua():
        if b["id"] != id_ and b["username"].lower() == data["username"].lower():
            raise ValueError("Username sudah dipakai.")
    if len(data["username"]) < 3:
        raise ValueError("Username minimal 3 karakter.")


def siapkan_tampilan(baris):
    return {**baris, "role": role_core.nama(baris["id_role"])}


def tambah(data):
    if len(data["password"]) < 4:
        raise ValueError("Password minimal 4 karakter.")
    data = {**data, "password": hash_password(data["password"])}
    validasi(data)
    daftar = semua()
    id_baru = max((b["id"] for b in daftar), default=0) + 1
    baris = {"id": id_baru, **data}
    daftar.append(baris)
    storage.simpan(TABEL, daftar)
    return baris


def ubah(id_, data):
    if "password" in data:
        if len(data["password"]) < 4:
            raise ValueError("Password minimal 4 karakter.")
        data = {**data, "password": hash_password(data["password"])}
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


def masuk(username, password):
    """Kembalikan data user jika username dan password cocok, selain itu None."""
    for u in semua():
        if u["username"] == username and u["password"] == hash_password(password):
            return u
    return None
