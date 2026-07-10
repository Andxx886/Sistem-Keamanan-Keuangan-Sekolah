
DATA_KEUANGAN_TETAP = [
    {"tanggal": "2026-07-01", "keterangan": "Dana BOS Reguler", "tipe": "Pemasukan", "jumlah": 50000000},
    {"tanggal": "2026-07-05", "keterangan": "Pembayaran Gaji Guru", "tipe": "Pengeluaran", "jumlah": 15000000},
    {"tanggal": "2026-07-10", "keterangan": "Perbaikan Fasilitas Lab", "tipe": "Pengeluaran", "jumlah": 8000000}
]

def hitung_total_saldo(daftar_data):
    """Fungsi kalkulasi untuk menghitung total saldo akhir"""
    total = 0
    for item in daftar_data:
        if item["tipe"] == "Pemasukan":
            total += item["jumlah"]
        else:
            total -= item["jumlah"]
    return total