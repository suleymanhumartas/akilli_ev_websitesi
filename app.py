from flask import Flask, render_template, request, render_template_string
import sqlite3

app = Flask(__name__)
DB_NAME = "teklifler.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS teklifler (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        ad_soyad TEXT,
                        telefon TEXT,
                        ilce TEXT,
                        mahalle TEXT,
                        ev_tipi TEXT,
                        sistemler TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def anasayfa():
    return render_template('index.html')

@app.route('/teklif-al', methods=['POST'])
def teklif_al():
    ad_soyad = request.form.get('ad_soyad')
    telefon = request.form.get('telefon')
    ilce = request.form.get('ilce')
    mahalle = request.form.get('mahalle')
    ev_tipi = request.form.get('ev_tipi')
    sistemler = request.form.get('sistemler')
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO teklifler (ad_soyad, telefon, ilce, mahalle, ev_tipi, sistemler) VALUES (?,?,?,?,?,?)",
                   (ad_soyad, telefon, ilce, mahalle, ev_tipi, sistemler))
    conn.commit()
    conn.close()
    
    return f"Teşekkürler {ad_soyad}, teklifiniz başarıyla veritabanına kaydedildi! <br><br><a href='/'>Geri Dön</a> | <a href='/admin'>Gelen Teklifleri Gör</a>"

@app.route('/admin')
def admin_paneli():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM teklifler")
    teklifler = cursor.fetchall()
    conn.close()
    
    # Basit bir admin arayüzü
    html = '''
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <title>Admin Paneli - Teklifler</title>
        <style>
            body { background-color: #121212; color: #fff; font-family: sans-serif; padding: 20px; }
            table { width: 100%; border-collapse: collapse; margin-top: 20px; }
            th, td { border: 1px solid #333; padding: 12px; text-align: left; }
            th { background-color: #1e1e1e; color: #00e5ff; }
            tr:nth-child(even) { background-color: #181818; }
            a { color: #00e5ff; text-decoration: none; }
        </style>
    </head>
    <body>
        <h2>Gelen Akıllı Ev Teklifleri</h2>
        <a href="/">&larr; Ana Sayfaya Dön</a>
        <table>
            <tr>
                <th>ID</th>
                <th>Ad Soyad</th>
                <th>Telefon</th>
                <th>İlçe</th>
                <th>Mahalle</th>
                <th>Ev Tipi</th>
                <th>İstenen Sistemler</th>
            </tr>
            {% for t in teklifler %}
            <tr>
                <td>{{ t[0] }}</td>
                <td>{{ t[1] }}</td>
                <td>{{ t[2] }}</td>
                <td>{{ t[3] }}</td>
                <td>{{ t[4] }}</td>
                <td>{{ t[5] }}</td>
                <td>{{ t[6] }}</td>
            </tr>
            {% endfor %}
        </table>
    </body>
    </html>
    '''
    return render_template_string(html, teklifler=teklifler)

if __name__ == '__main__':
    app.run(debug=True)
