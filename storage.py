
import copy
import json
import os

import seed

FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def _path(tabel):
    return os.path.join(FOLDER, f"{tabel}.json")


def simpan(tabel, data):
    os.makedirs(FOLDER, exist_ok=True)
    try:
        with open(_path(tabel), "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except OSError as e:
        raise RuntimeError(f"Gagal menyimpan {tabel}.json: {e}")


def muat(tabel):
    """Baca tabel dari JSON. Jika file belum ada atau rusak, pakai data awal."""
    try:
        with open(_path(tabel), "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        data = copy.deepcopy(seed.DATA_AWAL[tabel])
        simpan(tabel, data)
        return data
    except json.JSONDecodeError:
        print(f"Peringatan: {tabel}.json rusak, memakai data awal.")
        data = copy.deepcopy(seed.DATA_AWAL[tabel])
        simpan(tabel, data)
        return data
