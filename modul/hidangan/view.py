"""Tampilan modul hidangan."""
import util
from modul.kategori_hidangan import core as kategori_hidangan_core
from modul.hidangan import core

KOLOM = [("id", "ID"), ("kategori", "Kategori"), ("nama_hidangan", "Nama hidangan"), ("harga_dasar", "Harga dasar"), ("best_seller", "Best seller"), ("mengandung_soya", "Soya"), ("active", "Aktif")]


def tampilkan():
    util.cetak_tabel(KOLOM, [core.siapkan_tampilan(b) for b in core.semua()])


def tambah_data():
    util.tampilkan_pilihan("kategori hidangan", kategori_hidangan_core.semua(), "nama_kategori")
    id_kategori = util.input_int("ID kategori hidangan", minimal=1)
    nama_hidangan = util.input_teks("Nama hidangan")
    deskripsi = util.input_teks("Deskripsi")
    harga_dasar = util.input_desimal("Harga dasar (Rp, kosongkan jika belum ada)", minimal=0, boleh_kosong=True)
    recommended = util.input_ya_tidak("Recommended")
    best_seller = util.input_ya_tidak("Best seller")
    mengandung_soya = util.input_ya_tidak("Mengandung soya")
    active = util.input_ya_tidak("Aktif dijual")
    core.tambah({"id_kategori": id_kategori, "nama_hidangan": nama_hidangan, "deskripsi": deskripsi, "harga_dasar": harga_dasar, "recommended": recommended, "best_seller": best_seller, "mengandung_soya": mengandung_soya, "active": active})
    print("Hidangan berhasil ditambahkan.")


def ubah_data():
    id_ = util.input_int("ID hidangan yang diubah", minimal=1)
    lama = core.cari(id_)
    if lama is None:
        raise ValueError(f"Hidangan dengan ID {id_} tidak ditemukan.")
    print("Kosongkan (Enter) jika tidak ingin mengubah.")
    data = {}
    util.tampilkan_pilihan("kategori hidangan", kategori_hidangan_core.semua(), "nama_kategori")
    id_kategori = util.input_int(f"ID kategori hidangan [{lama['id_kategori']}]", minimal=1, boleh_kosong=True)
    if id_kategori is not None:
        data["id_kategori"] = id_kategori
    nama_hidangan = util.input_teks(f"Nama hidangan [{lama['nama_hidangan']}]", boleh_kosong=True)
    if nama_hidangan:
        data["nama_hidangan"] = nama_hidangan
    deskripsi = util.input_teks(f"Deskripsi [{lama['deskripsi']}]", boleh_kosong=True)
    if deskripsi:
        data["deskripsi"] = deskripsi
    harga_dasar = util.input_desimal(f"Harga dasar (Rp, kosongkan jika belum ada) [{lama['harga_dasar']}]", minimal=0, boleh_kosong=True)
    if harga_dasar is not None:
        data["harga_dasar"] = harga_dasar
    recommended = util.input_ya_tidak(f"Recommended [{lama['recommended']}]", boleh_kosong=True)
    if recommended is not None:
        data["recommended"] = recommended
    best_seller = util.input_ya_tidak(f"Best seller [{lama['best_seller']}]", boleh_kosong=True)
    if best_seller is not None:
        data["best_seller"] = best_seller
    mengandung_soya = util.input_ya_tidak(f"Mengandung soya [{lama['mengandung_soya']}]", boleh_kosong=True)
    if mengandung_soya is not None:
        data["mengandung_soya"] = mengandung_soya
    active = util.input_ya_tidak(f"Aktif dijual [{lama['active']}]", boleh_kosong=True)
    if active is not None:
        data["active"] = active
    if not data:
        print("Tidak ada perubahan.")
        return
    core.ubah(id_, data)
    print("Hidangan berhasil diubah.")


def hapus_data():
    id_ = util.input_int("ID hidangan yang dihapus", minimal=1)
    if core.cari(id_) is None:
        raise ValueError(f"Hidangan dengan ID {id_} tidak ditemukan.")
    if util.input_ya_tidak(f"Yakin hapus hidangan ID {id_}?"):
        core.hapus(id_)
        print("Hidangan berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def lihat():
    """Tampilan baca-saja (untuk barista)."""
    util.judul("Daftar Hidangan")
    tampilkan()
    util.jeda()


def menu():
    while True:
        util.judul("Kelola Hidangan")
        print("1. Tampilkan hidangan\n2. Tambah hidangan\n3. Ubah hidangan\n4. Hapus hidangan\n0. Kembali")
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
