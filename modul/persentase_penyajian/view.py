
import util
from modul.kategori_penyajian import core as kategori_penyajian_core
from modul.kategori_persentase import core as kategori_persentase_core
from modul.persentase_penyajian import core

KOLOM = [("id", "ID"), ("penyajian", "Penyajian"), ("persentase", "Kategori persentase"), ("persen", "Persen (%)")]


def tampilkan():
    util.cetak_tabel(KOLOM, [core.siapkan_tampilan(b) for b in core.semua()])


def tambah_data():
    util.tampilkan_pilihan("kategori penyajian", kategori_penyajian_core.semua(), "keterangan")
    id_kategori_penyajian = util.input_int("ID kategori penyajian", minimal=1)
    util.tampilkan_pilihan("kategori persentase", kategori_persentase_core.semua(), "kategori")
    id_kategori_persentase = util.input_int("ID kategori persentase", minimal=1)
    core.tambah({"id_kategori_penyajian": id_kategori_penyajian, "id_kategori_persentase": id_kategori_persentase})
    print("Data berhasil ditambahkan.")


def ubah_data():
    id_ = util.input_int("ID data yang diubah", minimal=1)
    lama = core.cari(id_)
    if lama is None:
        raise ValueError(f"Data dengan ID {id_} tidak ditemukan.")
    print("Kosongkan (Enter) jika tidak ingin mengubah.")
    data = {}
    util.tampilkan_pilihan("kategori penyajian", kategori_penyajian_core.semua(), "keterangan")
    id_kategori_penyajian = util.input_int(f"ID kategori penyajian [{lama['id_kategori_penyajian']}]", minimal=1, boleh_kosong=True)
    if id_kategori_penyajian is not None:
        data["id_kategori_penyajian"] = id_kategori_penyajian
    util.tampilkan_pilihan("kategori persentase", kategori_persentase_core.semua(), "kategori")
    id_kategori_persentase = util.input_int(f"ID kategori persentase [{lama['id_kategori_persentase']}]", minimal=1, boleh_kosong=True)
    if id_kategori_persentase is not None:
        data["id_kategori_persentase"] = id_kategori_persentase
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
        util.judul("Kelola Persentase Penyajian")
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
