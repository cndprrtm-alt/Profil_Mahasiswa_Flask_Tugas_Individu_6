from flask import Flask, render_template

app = Flask(__name__)

# Data sementara dari website Profil Mahasiswa (Tugas Individu 1–2)
mahasiswa = {
    "nama": "Muchamad Cindu Pratama",
    "nim": "1482500051",
    "program_studi": "Sistem dan Teknologi Informasi",
    "semester": 3,
    "total_sks": 38,
    "ipk": 3.28
}

mata_kuliah = [
    {
        "kode": "14823274",
        "nama": "Pemrograman Berorientasi Objek",
        "semester": 2,
        "sks": 4,
        "nilai": "A"
    },
    {
        "kode": "14823313",
        "nama": "Sistem Basis Data",
        "semester": 2,
        "sks": 3,
        "nilai": "B"
    },
    {
        "kode": "14823192",
        "nama": "Arsitektur dan Organisasi Komputer",
        "semester": 2,
        "sks": 2,
        "nilai": "D"
    },
    {
        "kode": "14823333",
        "nama": "Algoritma dan Struktur Data",
        "semester": 2,
        "sks": 3,
        "nilai": "AB"
    },
    {
        "kode": "14823372",
        "nama": "Statistika dan Probabilitas",
        "semester": 2,
        "sks": 2,
        "nilai": "B"
    },
    {
        "kode": "14823153",
        "nama": "Teknologi Informasi dan Aplikasi Bisnis Berkembang",
        "semester": 2,
        "sks": 3,
        "nilai": "AB"
    },
    {
        "kode": "14823393",
        "nama": "Interaksi Manusia Komputer",
        "semester": 2,
        "sks": 3,
        "nilai": "B"
    },
    {
        "kode": "14823103",
        "nama": "Konsep dan Fondasi Sistem Informasi",
        "semester": 1,
        "sks": 3,
        "nilai": "AB"
    },
    {
        "kode": "14823352",
        "nama": "Matematika Diskrit",
        "semester": 1,
        "sks": 2,
        "nilai": "B"
    },
    {
        "kode": "14823323",
        "nama": "Dasar Pemrograman",
        "semester": 1,
        "sks": 3,
        "nilai": "B"
    },
    {
        "kode": "14823532",
        "nama": "Bahasa Inggris",
        "semester": 1,
        "sks": 2,
        "nilai": "A"
    },
    {
        "kode": "14823012",
        "nama": "Etika Pengembangan Teknologi Siber",
        "semester": 1,
        "sks": 2,
        "nilai": "A"
    },
    {
        "kode": "14823342",
        "nama": "Aljabar Linier",
        "semester": 1,
        "sks": 2,
        "nilai": "AB"
    },
    {
        "kode": "14823362",
        "nama": "Kalkulus",
        "semester": 1,
        "sks": 2,
        "nilai": "AB"
    },
    {
        "kode": "14823202",
        "nama": "Sistem Operasi",
        "semester": 1,
        "sks": 2,
        "nilai": "B"
    }
]

@app.route("/")
def index():
    return render_template("index.html", mahasiswa=mahasiswa, mata_kuliah=mata_kuliah)

@app.route("/admin")
def admin_dashboard():
    statistik = [
        {"label": "Mata Kuliah", "nilai": len(mata_kuliah), "warna": "primary"},
        {"label": "Total SKS", "nilai": mahasiswa["total_sks"], "warna": "success"},
        {"label": "Pengguna", "nilai": 1, "warna": "warning"}
    ]
    return render_template("admin/dashboard.html", mahasiswa=mahasiswa,
                           statistik=statistik, mata_kuliah=mata_kuliah)

@app.route("/admin/produk")
def admin_produk():
    return render_template("admin/produk.html", mahasiswa=mahasiswa,
                           mata_kuliah=mata_kuliah)

if __name__ == "__main__":
    app.run(debug=True)
