import tkinter as tk
from tkinter import messagebox


database_kerusakan = {
    "RAM Rusak / Kotor": {
        "gejala": ["G01", "G02"],
        "solusi": "Coba lepas RAM, bersihkan pin kuningan dengan penghapus karet, lalu pasang kembali dengan rapat. Jika masih gagal, pertimbangkan ganti RAM."
    },
    "Power Supply (PSU) Lemah": {
        "gejala": ["G03", "G04"],
        "solusi": "Periksa tegangan PSU. Kemungkinan besar PSU tidak kuat mengangkat beban sistem. Ganti dengan PSU yang memiliki daya (Watt) murni yang sesuai."
    },
    "Overheat (Prosesor Terlalu Panas)": {
        "gejala": ["G05", "G06"],
        "solusi": "Bersihkan debu pada kipas/heatsink prosesor dan oleskan kembali pasta termal (thermal paste) yang baru pada prosesor."
    },
    "VGA Bermasalah": {
        "gejala": ["G07", "G08"],
        "solusi": "Update driver VGA Anda. Jika menggunakan VGA Card lepasan, bersihkan pinnya. Jika layar tetap bergaris, kemungkinan chip VGA rusak."
    },
    "Hardisk / SSD Corrupt": {
        "gejala": ["G09", "G10"],
        "solusi": "Segera backup data penting Anda jika masih bisa masuk Windows. Gunakan software pengecek kesehatan disk, dan bersiaplah mengganti Hardisk/SSD."
    }
}

semua_gejala = [
    ("G01", "Apakah komputer mengeluarkan bunyi BEEP berulang saat dinyalakan?"),
    ("G02", "Apakah layar blank hitam (no display) padahal mesin menyala?"),
    ("G03", "Apakah komputer tiba-tiba mati sendiri saat membuka aplikasi berat/game?"),
    ("G04", "Apakah kipas komputer berputar sebentar lalu mati lagi?"),
    ("G05", "Apakah komputer terasa sangat lambat (throttling) dan bodi terasa sangat panas?"),
    ("G06", "Apakah komputer sering mati mendadak setelah menyala beberapa lama?"),
    ("G07", "Apakah layar menampilkan gambar bergaris-garis (artifact) atau warna pecah?"),
    ("G08", "Apakah resolusi layar tiba-tiba menjadi sangat besar dan tidak bisa diubah?"),
    ("G09", "Apakah muncul tulisan 'Disk boot failure' atau 'No bootable device' saat menyala?"),
    ("G10", "Apakah proses booting ke Windows terasa tidak wajar / sangat lama?")
]

class SistemPakarKomputer:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar: Diagnosa Kerusakan Komputer")
        self.root.geometry("550x300")
        
        self.gejala_terpilih = []
        self.index_pertanyaan = 0
        
        self.label_tanya = tk.Label(root, text="Selamat Datang di Sistem Pakar Teknisi Komputer\nSilakan klik 'Mulai Diagnosa'", font=("Arial", 12), wraplength=500, justify="center")
        self.label_tanya.pack(pady=30)
        
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", command=self.mulai_tanya, font=("Arial", 10, "bold"), bg="#4CAF50", fg="white", width=15)
        self.btn_mulai.pack(pady=10)
        
        self.frame_jawaban = tk.Frame(root)
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", width=12, command=lambda: self.jawab('y'), bg="#2196F3", fg="white", font=("Arial", 10, "bold"))
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", width=12, command=lambda: self.jawab('t'), bg="#f44336", fg="white", font=("Arial", 10, "bold"))
        
        self.btn_ya.pack(side=tk.LEFT, padx=15)
        self.btn_tidak.pack(side=tk.LEFT, padx=15)

    def mulai_tanya(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0
        self.btn_mulai.pack_forget() 
        self.frame_jawaban.pack(pady=20)
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(semua_gejala):
            kode, teks = semua_gejala[self.index_pertanyaan]
            self.label_tanya.config(text=f"Pertanyaan {self.index_pertanyaan + 1}:\n\n{teks}")
        else:
            self.proses_hasil()

    def jawab(self, respon):
        if respon == 'y':
            kode = semua_gejala[self.index_pertanyaan][0]
            self.gejala_terpilih.append(kode)
            
        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil_diagnosa = []
        
        for kerusakan, data in database_kerusakan.items():
            if all(syarat in self.gejala_terpilih for syarat in data["gejala"]):
                hasil_diagnosa.append(f"Kerusakan: {kerusakan}\nSolusi: {data['solusi']}")
        
        if hasil_diagnosa: 
            kesimpulan = "\n\n".join(hasil_diagnosa)
            pesan = f"Berdasarkan analisa, berikut hasilnya:\n\n{kesimpulan}"
        else:
            pesan = "Maaf, sistem tidak dapat mendeteksi kerusakan secara pasti berdasarkan gejala yang Anda masukkan.\n\nSaran: Silakan bawa perangkat Anda ke teknisi komputer terdekat untuk pengecekan fisik menyeluruh."
            
        messagebox.showinfo("Hasil Diagnosa", pesan)
        
        
        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=10)
        self.btn_mulai.config(text="Ulangi Diagnosa")
        self.label_tanya.config(text="Diagnosa Selesai. Apakah Anda ingin mengulang?")

if __name__ == "__main__":
    root = tk.Tk()
    app = SistemPakarKomputer(root)
    root.mainloop()