"""Tampilan modul user."""
import util
from modul.role import core as role_core
from modul.user import core

KOLOM = [("id", "ID"), ("role", "Role"), ("username", "Username"), ("nama", "Nama")]


def tampilkan():
    util.cetak_tabel(KOLOM, [core.siapkan_tampilan(b) for b in core.semua()])


def tambah_data():
    util.tampilkan_pilihan("role", role_core.semua(), "nama_role")
    id_role = util.input_int("ID role", minimal=1)
    username = util.input_teks("Username")
    password = util.input_teks("Password")
    nama = util.input_teks("Nama lengkap")
    core.tambah({"id_role": id_role, "username": username, "password": password, "nama": nama})
    print("User berhasil ditambahkan.")


def ubah_data():
    id_ = util.input_int("ID user yang diubah", minimal=1)
    lama = core.cari(id_)
    if lama is None:
        raise ValueError(f"User dengan ID {id_} tidak ditemukan.")
    print("Kosongkan (Enter) jika tidak ingin mengubah.")
    data = {}
    util.tampilkan_pilihan("role", role_core.semua(), "nama_role")
    id_role = util.input_int(f"ID role [{lama['id_role']}]", minimal=1, boleh_kosong=True)
    if id_role is not None:
        data["id_role"] = id_role
    username = util.input_teks(f"Username [{lama['username']}]", boleh_kosong=True)
    if username:
        data["username"] = username
    password = util.input_teks(f"Password", boleh_kosong=True)
    if password:
        data["password"] = password
    nama = util.input_teks(f"Nama lengkap [{lama['nama']}]", boleh_kosong=True)
    if nama:
        data["nama"] = nama
    if not data:
        print("Tidak ada perubahan.")
        return
    core.ubah(id_, data)
    print("User berhasil diubah.")


def hapus_data():
    id_ = util.input_int("ID user yang dihapus", minimal=1)
    if core.cari(id_) is None:
        raise ValueError(f"User dengan ID {id_} tidak ditemukan.")
    if util.input_ya_tidak(f"Yakin hapus user ID {id_}?"):
        core.hapus(id_)
        print("User berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def menu():
    while True:
        util.judul("Kelola User")
        print("1. Tampilkan user\n2. Tambah user\n3. Ubah user\n4. Hapus user\n0. Kembali")
        pilihan = util.input_int("Masukkan pilihan Anda", 0, 4)
        if pilihan == 0:
            return
        try:
            if pilihan == 1:
                tampilkan()
            elif pilihan == 2:
                tambah_data()
            elif pilihan == 3:
                ubah_data()
            else:
                hapus_data()
        except ValueError as e:
            print(f"Gagal: {e}")
        except RuntimeError as e:
            print(f"Kesalahan penyimpanan: {e}")
        util.jeda()
