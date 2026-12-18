
import util
from modul.kategori_penyajian import core as kategori_penyajian_core
from modul.metode_pembayaran import core as metode_pembayaran_core
from modul.transaksi import core
from modul.transaksi_detail import view as detail_view
from modul.user import core as user_core


def pilih_id(nama, modul_core, kunci_label, label):
    """Tampilkan pilihan lalu minta ID sampai valid."""
    util.tampilkan_pilihan(nama, modul_core.semua(), kunci_label)
    while True:
        id_ = util.input_int(label, minimal=1)
        if modul_core.cari(id_):
            return id_
        print("ID tidak ditemukan, coba lagi.")


def cetak_struk(t):
    util.judul("STRUK JANJI JIWA")
    print(f"No      : {t['no_transaksi']}")
    print(f"Tanggal : {t['tanggal']} {t['waktu']}")
    print(f"Pemesan : {t['nama_pemesan']}")
    print(f"Kasir   : {user_core.nama(t['id_user'])}")
    print(f"Layanan : {kategori_penyajian_core.nama(t['id_kategori_penyajian'])}")
    print("-" * 44)
    detail_view.tampilkan_detail_struk(t["id"])
    print("-" * 44)
    for label, kunci in [("Total", "total_transaksi"), ("Biaya layanan", "total_biaya_layanan"),
                         ("Pajak restoran", "total_pajak_restoran"), ("Total bayar", "total_bayar"),
                         ("Uang", "uang"), ("Kembali", "kembali")]:
        print(f"{label:<16}: {util.rupiah(t[kunci]):>20}")
    print("-" * 44)
    print("Terima kasih, sampai jumpa lagi!")


def bayar(user, pemesan, id_penyajian, keranjang):
    rincian = core.hitung_rincian(keranjang, id_penyajian)
    detail_view.tampilkan_keranjang(keranjang)
    print(f"\nTotal          : {util.rupiah(rincian['total_transaksi'])}")
    print(f"Biaya layanan  : {util.rupiah(rincian['total_biaya_layanan'])}")
    print(f"Pajak restoran : {util.rupiah(rincian['total_pajak_restoran'])}")
    print(f"TOTAL BAYAR    : {util.rupiah(rincian['total_bayar'])}\n")
    id_metode = pilih_id("metode pembayaran", metode_pembayaran_core, "keterangan", "ID metode pembayaran")
    while True:
        uang = util.input_desimal("Uang dibayarkan (Rp)", minimal=0)
        if uang >= rincian["total_bayar"]:
            break
        print("Uang kurang dari total bayar.")
    hasil = core.simpan(pemesan, user["id"], id_penyajian, id_metode, uang, keranjang)
    cetak_struk(hasil)


def transaksi_baru(user):
    util.judul("Transaksi Baru")
    pemesan = util.input_teks("Nama pemesan")
    id_penyajian = pilih_id("kategori penyajian", kategori_penyajian_core, "keterangan", "ID kategori penyajian")
    keranjang = []
    while True:
        print("\n1. Tambah hidangan\n2. Hapus item\n3. Lihat keranjang\n4. Bayar\n0. Batalkan transaksi")
        pilihan = util.input_int("Masukkan pilihan Anda", 0, 4)
        try:
            if pilihan == 1:
                detail_view.tambah_item(keranjang, id_penyajian)
            elif pilihan == 2:
                detail_view.hapus_item(keranjang)
            elif pilihan == 3:
                detail_view.tampilkan_keranjang(keranjang)
            elif pilihan == 4:
                if not keranjang:
                    raise ValueError("Keranjang masih kosong.")
                bayar(user, pemesan, id_penyajian, keranjang)
                return
            else:
                print("Transaksi dibatalkan.")
                return
        except ValueError as e:
            print(f"Gagal: {e}")


def riwayat():
    util.judul("Riwayat Transaksi")
    util.cetak_tabel([("no_transaksi", "No transaksi"), ("tanggal", "Tanggal"), ("nama_pemesan", "Pemesan"),
                      ("penyajian", "Penyajian"), ("total_bayar", "Total bayar"), ("laba_kotor", "Laba kotor")],
                     [core.siapkan_tampilan(t) for t in core.semua()])


def lihat_detail():
    no = util.input_teks("Nomor transaksi")
    t = core.cari_by_nomor(no)
    if t is None:
        raise ValueError("Transaksi tidak ditemukan.")
    cetak_struk(t)


def menu(user):
    while True:
        util.judul("Transaksi")
        print("1. Transaksi baru\n2. Riwayat transaksi\n3. Lihat struk transaksi\n0. Kembali")
        pilihan = util.input_int("Masukkan pilihan Anda", 0, 3)
        if pilihan == 0:
            return
        try:
            if pilihan == 1:
                transaksi_baru(user)
            elif pilihan == 2:
                riwayat()
            else:
                lihat_detail()
        except ValueError as e:
            print(f"Gagal: {e}")
        except RuntimeError as e:
            print(f"Kesalahan penyimpanan: {e}")
        util.jeda()
