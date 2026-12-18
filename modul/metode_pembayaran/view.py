
import util
from modul.metode_pembayaran import core

KOLOM = [("id", "ID"), ("keterangan", "Keterangan"), ("beban_persen", "Beban (%)")]


def tampilkan():
    util.cetak_tabel(KOLOM, core.semua())


def tambah_data():
    keterangan = util.input_teks("Keterangan")
    beban_persen = util.input_desimal("Beban persen (0-100)", minimal=0)
    core.tambah({"keterangan": keterangan, "beban_persen": beban_persen})
    print("Data berhasil ditambahkan.")


def ubah_data():
    id_ = util.input_int("ID data yang diubah", minimal=1)
    lama = core.cari(id_)
    if lama is None:
        raise ValueError(f"Data dengan ID {id_} tidak ditemukan.")
    print("Kosongkan (Enter) jika tidak ingin mengubah.")
    data = {}
    keterangan = util.input_teks(f"Keterangan [{lama['keterangan']}]", boleh_kosong=True)
    if keterangan:
        data["keterangan"] = keterangan
    beban_persen = util.input_desimal(f"Beban persen (0-100) [{lama['beban_persen']}]", minimal=0, boleh_kosong=True)
    if beban_persen is not None:
        data["beban_persen"] = beban_persen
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
        util.judul("Kelola Metode Pembayaran")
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
