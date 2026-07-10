from flask import Flask, render_template, request, redirect, url_for
from constants import DATA_KEUANGAN_TETAP, hitung_total_saldo

app = Flask(__name__)


data_keuangan_biasa = list(DATA_KEUANGAN_TETAP)


status_keamanan = "Biasa"

@app.route('/', methods=['GET', 'POST'])
def dashboard():
    global status_keamanan, data_keuangan_biasa
    

    if status_keamanan == "Tinggi":
        data_tampil = DATA_KEUANGAN_TETAP
    else:
        data_tampil = data_keuangan_biasa

    if request.method == 'POST':
        
        keterangan = request.form.get('keterangan')
        tipe = request.form.get('tipe')
        jumlah = request.form.get('jumlah', 0)

       
        if status_keamanan == "Tinggi":
            return "Akses Ditolak! Mode Keamanan Tinggi Aktif: Isi web tidak dapat diubah atau ditambah.", 403
        else:
         
            if keterangan and jumlah:
                data_keuangan_biasa.append({
                    "tanggal": "2026-07-11",
                    "keterangan": keterangan,
                    "tipe": tipe,
                    "jumlah": int(jumlah)
                })
            return redirect(url_for('dashboard'))

    saldo = hitung_total_saldo(data_tampil)
    return render_template('dashboard.html', data=data_tampil, saldo=saldo, mode=status_keamanan)

@app.route('/pengaturan-keamanan', methods=['GET', 'POST'])
def pengaturan_keamanan():
    global status_keamanan
    if request.method == 'POST':
    
        mode_baru = request.form.get('mode')
        if mode_baru in ["Biasa", "Tinggi"]:
            status_keamanan = mode_baru
        return redirect(url_for('dashboard'))
    
    return render_template('status.html', mode=status_keamanan)

if __name__ == '__main__':
    app.run(debug=True)