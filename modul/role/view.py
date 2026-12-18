"""Tampilan modul role."""
import util
from modul.role import core

KOLOM = [("id", "ID"), ("nama_role", "Nama role")]


def tampilkan():
    util.cetak_tabel(KOLOM, core.semua())


def tambah_data():
    nama_role = util.input_teks("Nama role")
    core.tambah({"nama_role": nama_role})
    print("Role berhasil ditambahkan.")


def ubah_data():
    id_ = util.input_int("ID role yang diubah", minimal=1)
    lama = core.cari(id_)
    if lama is None:
        raise ValueError(f"Role dengan ID {id_} tidak ditemukan.")
    print("Kosongkan (Enter) jika tidak ingin mengubah.")
    data = {}
    nama_role = util.input_teks(f"Nama role [{lama['nama_role']}]", boleh_kosong=True)
    if nama_role:
        data["nama_role"] = nama_role
    if not data:
        print("Tidak ada perubahan.")
        return
    core.ubah(id_, data)
    print("Role berhasil diubah.")


def hapus_data():
    id_ = util.input_int("ID role yang dihapus", minimal=1)
    if core.cari(id_) is None:
        raise ValueError(f"Role dengan ID {id_} tidak ditemukan.")
    if util.input_ya_tidak(f"Yakin hapus role ID {id_}?"):
        core.hapus(id_)
        print("Role berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def menu():
    while True:
        util.judul("Kelola Role")
        print("1. Tampilkan role\n2. Tambah role\n3. Ubah role\n4. Hapus role\n0. Kembali")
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
