"""Modul 11 - Transaksi Detail: item hidangan pada sebuah transaksi.

File core: logika dan penyimpanan data modul.
"""
import storage
from modul.hidangan import core as hidangan_core
from modul.kategori_hidangan import core as kategori_hidangan_core
from modul.persentase_penyajian import core as persentase_penyajian_core

TABEL = "transaksi_detail"
KODE_MARKUP = (1, 2)  # kategori perhitungan: Harga Dasar dan Markup Channel


def semua():
    return storage.muat(TABEL)


def hitung_harga_jual(id_hidangan, id_penyajian):
    """harga_jual = harga_dasar * (1 + total markup penyajian / 100)."""
    h = hidangan_core.cari(id_hidangan)
    if h is None or h["harga_dasar"] is None:
        raise ValueError("Hidangan tidak ditemukan atau belum memiliki harga.")
    markup = persentase_penyajian_core.jumlah_persen(id_penyajian, KODE_MARKUP)
    return round(h["harga_dasar"] * (1 + markup / 100), 2)


def buat_item(id_hidangan, qty, catatan, id_penyajian):
    """Buat satu item keranjang (belum disimpan ke file)."""
    h = hidangan_core.cari(id_hidangan)
    if h is None or not h["active"]:
        raise ValueError("Hidangan tidak tersedia.")
    if qty < 1:
        raise ValueError("Jumlah (qty) minimal 1.")
    harga = hitung_harga_jual(id_hidangan, id_penyajian)
    return {"id_hidangan": id_hidangan, "nama_hidangan": h["nama_hidangan"], "harga_jual": harga,
            "qty": qty, "sub_total": round(harga * qty, 2), "catatan": catatan}


def simpan_semua(id_transaksi, keranjang):
    """Simpan seluruh item keranjang sebagai detail dari satu transaksi."""
    daftar = semua()
    id_baru = max((d["id"] for d in daftar), default=0)
    for item in keranjang:
        id_baru += 1
        daftar.append({"id": id_baru, "id_transaksi": id_transaksi, "id_hidangan": item["id_hidangan"],
                       "harga_jual": item["harga_jual"], "qty": item["qty"],
                       "sub_total": item["sub_total"], "catatan": item["catatan"] or None})
    storage.simpan(TABEL, daftar)


def detail_dari(id_transaksi):
    return [{**d, "nama_hidangan": hidangan_core.nama(d["id_hidangan"])}
            for d in semua() if d["id_transaksi"] == id_transaksi]


def menu_dengan_harga(id_penyajian):
    """Daftar hidangan aktif beserta harga jual untuk penyajian tertentu."""
    return [{**h, "harga_jual": hitung_harga_jual(h["id"], id_penyajian),
             "kategori": kategori_hidangan_core.nama(h["id_kategori"])}
            for h in hidangan_core.daftar_aktif()]
