"""Program Kasir Janji Jiwa (CLI) - menu utama."""
import util
from modul.hidangan import view as hidangan
from modul.kategori_hidangan import view as kategori_hidangan
from modul.kategori_penyajian import view as kategori_penyajian
from modul.kategori_perhitungan import view as kategori_perhitungan
from modul.kategori_persentase import view as kategori_persentase
from modul.metode_pembayaran import view as metode_pembayaran
from modul.persentase_penyajian import view as persentase_penyajian
from modul.role import view as role
from modul.transaksi import view as transaksi
from modul.role import core as role_core
from modul.user import core as user_core
from modul.user import view as user_view


def login():
    util.judul("Login Kasir Janji Jiwa")
    for _ in range(3):
        username = util.input_teks("Username")
        password = util.input_teks("Password")
        akun = user_core.masuk(username, password)
        if akun:
            return akun
        print("Username atau password salah.")
    return None


def daftar_menu(akun):
    """Daftar menu sesuai role: admin penuh, barista hanya lihat hidangan, lainnya transaksi."""
    nama_role = role_core.nama(akun["id_role"]).lower()
    if nama_role == "admin":
        return [("Kelola kategori hidangan", kategori_hidangan.menu),
                ("Kelola hidangan", hidangan.menu),
                ("Kelola kategori penyajian", kategori_penyajian.menu),
                ("Kelola kategori perhitungan", kategori_perhitungan.menu),
                ("Kelola kategori persentase", kategori_persentase.menu),
                ("Kelola persentase penyajian", persentase_penyajian.menu),
                ("Kelola metode pembayaran", metode_pembayaran.menu),
                ("Kelola role", role.menu),
                ("Kelola user", user_view.menu),
                ("Transaksi", lambda: transaksi.menu(akun))]
    if nama_role == "barista":
        return [("Lihat daftar hidangan", hidangan.lihat)]
    return [("Transaksi", lambda: transaksi.menu(akun))]


def menu_utama(akun):
    menu = daftar_menu(akun)
    while True:
        util.judul("Program Kasir Janji Jiwa")
        print(f"Login sebagai: {akun['nama']}\n")
        for i, (label, _) in enumerate(menu, 1):
            print(f"{i}. {label}")
        print("0. Keluar")
        pilihan = util.input_int("Masukkan pilihan Anda", 0, len(menu))
        if pilihan == 0:
            return
        menu[pilihan - 1][1]()


def main():
    try:
        akun = login()
        if akun is None:
            print("Gagal login 3 kali. Program ditutup.")
            return
        menu_utama(akun)
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")
    print("Terima kasih telah menggunakan Program Kasir Janji Jiwa.")


if __name__ == "__main__":
    main()
