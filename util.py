 
"""Fungsi bantu input/output untuk tampilan CLI."""
from datetime import datetime

KUNCI_RUPIAH = {"harga_dasar", "harga_jual", "sub_total", "total_transaksi", "total_biaya_layanan",
                "total_pajak_restoran", "total_bayar", "uang", "kembali", "laba_kotor"}


def rupiah(angka):
    if angka is None:
        return "-"
    teks = f"{angka:,.0f}" if float(angka).is_integer() else f"{angka:,.2f}"
    return "Rp " + teks.replace(",", "X").replace(".", ",").replace("X", ".")


def format_nilai(kunci, nilai):
    if isinstance(nilai, bool):
        return "Ya" if nilai else "Tidak"
    if nilai is None:
        return "-"
    if kunci in KUNCI_RUPIAH:
        return rupiah(nilai)
    return str(nilai)


def judul(teks):
    print("\n" + "-" * 44)
    print(teks)
    print("-" * 44)


def input_teks(label, boleh_kosong=False):
    while True:
        nilai = input(f"{label}: ").strip()
        if nilai or boleh_kosong:
            return nilai
        print("Input tidak boleh kosong.")


def input_int(label, minimal=None, maksimal=None, boleh_kosong=False):
    while True:
        mentah = input(f"{label}: ").strip()
        if boleh_kosong and mentah == "":
            return None
        try:
            nilai = int(mentah)
        except ValueError:
            print("Masukkan angka bulat yang valid.")
            continue
        if minimal is not None and nilai < minimal:
            print(f"Nilai minimal {minimal}.")
        elif maksimal is not None and nilai > maksimal:
            print(f"Nilai maksimal {maksimal}.")
        else:
            return nilai


def input_desimal(label, minimal=None, boleh_kosong=False):
    while True:
        mentah = input(f"{label}: ").strip().replace(",", ".")
        if boleh_kosong and mentah == "":
            return None
        try:
            nilai = float(mentah)
        except ValueError:
            print("Masukkan angka yang valid.")
            continue
        if minimal is not None and nilai < minimal:
            print(f"Nilai minimal {minimal}.")
        else:
            return int(nilai) if nilai.is_integer() else nilai


def input_ya_tidak(label, boleh_kosong=False):
    while True:
        mentah = input(f"{label} (y/n): ").strip().lower()
        if mentah in ("y", "ya"):
            return True
        if mentah in ("n", "tidak", "t"):
            return False
        if boleh_kosong and mentah == "":
            return None
        print("Jawab dengan y atau n.")


def cetak_tabel(kolom, baris):
    """kolom: list (kunci, judul); baris: list dict."""
    if not baris:
        print("(data kosong)")
        return
    teks = [[format_nilai(k, b.get(k)) for k, _ in kolom] for b in baris]
    lebar = [max(len(j), *(len(r[i]) for r in teks)) for i, (_, j) in enumerate(kolom)]
    print(" | ".join(j.ljust(lebar[i]) for i, (_, j) in enumerate(kolom)))
    print("-+-".join("-" * w for w in lebar))
    for r in teks:
        print(" | ".join(r[i].ljust(lebar[i]) for i in range(len(kolom))))


def sekarang():
    n = datetime.now()
    return n.strftime("%Y-%m-%d"), n.strftime("%H:%M:%S")


def jeda():
    input("\nTekan Enter untuk melanjutkan...")


def tampilkan_pilihan(nama, daftar, kunci_label):
    """Tampilkan daftar pilihan (id dan nama) agar pengguna tahu ID yang bisa dipilih."""
    print(f"  Pilihan {nama}:")
    for b in daftar:
        print(f"    {b['id']}. {b[kunci_label]}")


