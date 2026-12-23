# Profil Mahasiswa - Flask

Project hasil integrasi website Profil Mahasiswa ke Flask untuk Tugas Individu 6.

## Menjalankan project
1. Install Python 3.
2. Buka terminal pada folder project.
3. Buat virtual environment (opsional): `python -m venv venv`
4. Aktifkan: Windows `venv\Scripts\activate`
5. Install Flask: `pip install flask`
6. Jalankan: `python app.py`
7. Buka `http://127.0.0.1:5000` untuk website dan `http://127.0.0.1:5000/admin` untuk dashboard.

## Struktur
- `app.py`: route Flask dan data Python.
- `templates/`: template Jinja2 dengan inheritance.
- `static/css`, `static/js`, `static/img`: aset statis yang dipanggil menggunakan `url_for`.

Catatan: dashboard ini merupakan contoh tampilan admin untuk tugas; autentikasi/otorisasi belum diterapkan.
