
import storage
import util
from modul.kategori_penyajian import core as kategori_penyajian_core
from modul.metode_pembayaran import core as metode_pembayaran_core
from modul.persentase_penyajian import core as persentase_penyajian_core
from modul.transaksi_detail import core as transaksi_detail_core
from modul.user import core as user_core

TABEL = "transaksi"
KODE_LAYANAN = (3,)  # kategori perhitungan: Struk Subtotal
KODE_PAJAK = (4,)    # kategori perhitungan: Struk Pajak


def semua():
    return storage.muat(TABEL)


def hitung_rincian(keranjang, id_penyajian):
    """Hitung total, biaya layanan, pajak, dan total bayar dari keranjang."""
    total = round(sum(item["sub_total"] for item in keranjang), 2)
    layanan = round(total * persentase_penyajian_core.jumlah_persen(id_penyajian, KODE_LAYANAN) / 100, 2)
    pajak = round((total + layanan) * persentase_penyajian_core.jumlah_persen(id_penyajian, KODE_PAJAK) / 100, 2)
    return {"total_transaksi": total, "total_biaya_layanan": layanan,
            "total_pajak_restoran": pajak, "total_bayar": round(total + layanan + pajak, 2)}


def hitung_laba_kotor(total_bayar, id_metode):
    metode = metode_pembayaran_core.cari(id_metode)
    return round(total_bayar * (1 - metode["beban_persen"] / 100), 2)


def buat_nomor(id_penyajian, tanggal, urutan):
    """Format: JJ-<inisial penyajian>-<yyyymmdd>-<urutan 3 digit>, contoh JJ-DI-20261212-001."""
    ket = kategori_penyajian_core.nama(id_penyajian)
    kode = "".join(kata[0] for kata in ket.split()[:2]).upper()
    return f"JJ-{kode}-{tanggal.replace('-', '')}-{urutan:03d}"


def simpan(nama_pemesan, id_user, id_penyajian, id_metode, uang, keranjang):
    """Validasi, hitung, dan simpan transaksi beserta detailnya. Mengembalikan data transaksi."""
    if not keranjang:
        raise ValueError("Keranjang masih kosong.")
    if kategori_penyajian_core.cari(id_penyajian) is None:
        raise ValueError("Kategori penyajian tidak ditemukan.")
    if metode_pembayaran_core.cari(id_metode) is None:
        raise ValueError("Metode pembayaran tidak ditemukan.")
    rincian = hitung_rincian(keranjang, id_penyajian)
    if uang < rincian["total_bayar"]:
        raise ValueError("Uang yang dibayarkan kurang dari total bayar.")
    tanggal, waktu = util.sekarang()
    daftar = semua()
    id_baru = max((t["id"] for t in daftar), default=0) + 1
    transaksi = {"id": id_baru, "no_transaksi": buat_nomor(id_penyajian, tanggal, id_baru),
                 "tanggal": tanggal, "waktu": waktu, "nama_pemesan": nama_pemesan, "id_user": id_user,
                 "id_kategori_penyajian": id_penyajian, **rincian, "id_metode_pembayaran": id_metode,
                 "uang": uang, "kembali": round(uang - rincian["total_bayar"], 2),
                 "laba_kotor": hitung_laba_kotor(rincian["total_bayar"], id_metode)}
    daftar.append(transaksi)
    storage.simpan(TABEL, daftar)
    transaksi_detail_core.simpan_semua(id_baru, keranjang)
    return transaksi


def siapkan_tampilan(t):
    return {**t, "penyajian": kategori_penyajian_core.nama(t["id_kategori_penyajian"]),
            "kasir": user_core.nama(t["id_user"])}


def cari_by_nomor(no_transaksi):
    for t in semua():
        if t["no_transaksi"].lower() == no_transaksi.lower():
            return t
    return None
