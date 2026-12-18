"""Tampilan modul Transaksi Detail: keranjang dan item hidangan pada transaksi."""
import util
from modul.transaksi_detail import core


def tampilkan_keranjang(keranjang):
    if not keranjang:
        print("(keranjang kosong)")
        return
    baris = [{"no": i, **item, "catatan": item["catatan"] or "-"} for i, item in enumerate(keranjang, 1)]
    util.cetak_tabel([("no", "No"), ("nama_hidangan", "Hidangan"), ("harga_jual", "Harga"),
                      ("qty", "Qty"), ("sub_total", "Subtotal"), ("catatan", "Catatan")], baris)


def tambah_item(keranjang, id_penyajian):
    menu = core.menu_dengan_harga(id_penyajian)
    util.cetak_tabel([("id", "ID"), ("kategori", "Kategori"), ("nama_hidangan", "Hidangan"),
                      ("harga_jual", "Harga")], menu)
    id_h = util.input_int("ID hidangan", minimal=1)
    qty = util.input_int("Jumlah (qty)", minimal=1)
    catatan = util.input_teks("Catatan (Enter jika tidak ada)", boleh_kosong=True)
    keranjang.append(core.buat_item(id_h, qty, catatan, id_penyajian))
    print("Hidangan ditambahkan ke keranjang.")


def hapus_item(keranjang):
    if not keranjang:
        raise ValueError("Keranjang masih kosong.")
    tampilkan_keranjang(keranjang)
    no = util.input_int("Nomor item yang dihapus", 1, len(keranjang))
    keranjang.pop(no - 1)
    print("Item dihapus.")


def tampilkan_detail_struk(id_transaksi):
    for d in core.detail_dari(id_transaksi):
        print(f"{d['nama_hidangan']}")
        print(f"   {d['qty']} x {util.rupiah(d['harga_jual'])} = {util.rupiah(d['sub_total'])}")
        if d["catatan"]:
            print(f"   Catatan: {d['catatan']}")
