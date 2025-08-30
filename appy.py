from flask import Flask, render_template, request, redirect, make_response
import sqlite3
import datetime
import platform

app = Flask(__name__)

# Crear base de datos si no existe
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS registros (
            id INTEGER PRIMARY KEY,
            email TEXT,
            password TEXT,
            user_agent TEXT,
            ip_local TEXT,
            timestamp TEXT,
            cookie TEXT,
            geoloc TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user_agent = request.headers.get('User-Agent')
        ip_local = request.remote_addr or "127.0.0.1"
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cookie = request.cookies.get('sim_cookie', 'not_set')
        geoloc = request.form.get('geoloc', '')

        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('INSERT INTO registros (email, password, user_agent, ip_local, timestamp, cookie, geoloc) VALUES (?, ?, ?, ?, ?, ?, ?)',
                  (email, password, user_agent, ip_local, timestamp, cookie, geoloc))
        conn.commit()
        conn.close()

        return redirect('/panel')
    
    resp = make_response(render_template('login.html'))
    resp.set_cookie('sim_cookie', 'demo_value')
    return resp

@app.route('/panel')
def panel():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT * FROM registros ORDER BY id DESC')
    data = c.fetchall()
    conn.close()
    return render_template('panel.html', registros=data)

if __name__ == '__main__':
    app.run(debug=True)
