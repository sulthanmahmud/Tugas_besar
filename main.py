"""Program Kasir Janji Jiwa (CLI) - titik masuk: login lalu menu utama."""
import menu
import util
from modul.user import core as user_core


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


def main():
    try:
        akun = login()
        if akun is None:
            print("Gagal login 3 kali. Program ditutup.")
            return
        menu.menu_utama(akun)
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")
    print("Terima kasih telah menggunakan Program Kasir Janji Jiwa.")


if __name__ == "__main__":
    main()
