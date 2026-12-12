
import util
from modul.kategori_hidangan import core

KOLOM = [("id", "ID"), ("nama_kategori", "Nama kategori"), ("is_hidangan", "Hidangan?")]


def tampilkan():
    util.cetak_tabel(KOLOM, core.semua())


def tambah_data():
    nama_kategori = util.input_teks("Nama kategori")
    is_hidangan = util.input_ya_tidak("Berisi hidangan makanan/minuman")
    core.tambah({"nama_kategori": nama_kategori, "is_hidangan": is_hidangan})
    print("Data berhasil ditambahkan.")


def ubah_data():
    id_ = util.input_int("ID data yang diubah", minimal=1)
    lama = core.cari(id_)
    if lama is None:
        raise ValueError(f"Data dengan ID {id_} tidak ditemukan.")
    print("Kosongkan (Enter) jika tidak ingin mengubah.")
    data = {}
    nama_kategori = util.input_teks(f"Nama kategori [{lama['nama_kategori']}]", boleh_kosong=True)
    if nama_kategori:
        data["nama_kategori"] = nama_kategori
    is_hidangan = util.input_ya_tidak(f"Berisi hidangan makanan/minuman [{lama['is_hidangan']}]", boleh_kosong=True)
    if is_hidangan is not None:
        data["is_hidangan"] = is_hidangan
    if not data:
        print("Tidak ada perubahan.")
        return
    core.ubah(id_, data)
    print("Data berhasil diubah.")


def hapus_data():
    id_ = util.input_int("ID data yang dihapus", minimal=1)
    if core.cari(id_) is None:
        raise ValueError(f"Data dengan ID {id_} tidak ditemukan.")
    if util.input_ya_tidak(f"Yakin hapus data ID {id_}?"):
        core.hapus(id_)
        print("Data berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def menu():
    while True:
        util.judul("Kelola Kategori Hidangan")
        print("1. Tampilkan data\n2. Tambah data\n3. Ubah data\n4. Hapus data\n0. Kembali")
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
