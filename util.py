def judul(teks):
    print("=" * 30)
    print(teks.center(30))
    print("=" * 30)

def input_teks(label):
    return input(f"{label}: ").strip()
def input_int(label, minimum=None, maksimum=None):
    while True:
        try:
            nilai = int(input(f"{label}: "))
        except ValueError:
            print("Input harus berupa angka bulat.")
            continue

        if minimum is not None and nilai < minimum:
            print(f"Nilai minimal {minimum}.")
            continue
        if maksimum is not None and nilai > maksimum:
            print(f"Nilai maksimal {maksimum}.")
            continue

        return nilai
def cetak_tabel(kolom, data):
    if not data:
        print("Data masih kosong.")
        return

    # Ubah semua baris jadi list of string
    baris_teks = []
    for baris in data:
        if isinstance(baris, dict):
            # ambil nilai sesuai urutan kolom (kalau KOLOM berupa nama key)
            nilai = [baris.get(k, "") for k in kolom]
        else:
            nilai = list(baris)
        baris_teks.append([str(n) for n in nilai])

    header = [str(k) for k in kolom]

    # Hitung lebar tiap kolom
    lebar = [len(h) for h in header]
    for baris in baris_teks:
        for i, sel in enumerate(baris):
            lebar[i] = max(lebar[i], len(sel))

    garis = "+-" + "-+-".join("-" * l for l in lebar) + "-+"

    print(garis)
    print("| " + " | ".join(h.ljust(lebar[i]) for i, h in enumerate(header)) + " |")
    print(garis)
    for baris in baris_teks:
        print("| " + " | ".join(s.ljust(lebar[i]) for i, s in enumerate(baris)) + " |")
    print(garis)