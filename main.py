from flaskr import app
from flask import render_template, request, redirect, url_for
import sqlite3, os

# DBファイルを常に flaskr フォルダ直下に固定
BASEDIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASEDIR, 'database.db')

# 起動時にテーブルが無ければ作る
def ensure_tables():
    con = sqlite3.connect(DATABASE)
    con.execute("""
        CREATE TABLE IF NOT EXISTS books (
            title TEXT,
            price INTEGER,
            arrival_day TEXT
        )
    """)
    con.commit()
    con.close()

ensure_tables()

@app.route('/')
def index():
    con = sqlite3.connect(DATABASE)
    rows = con.execute('SELECT title, price, arrival_day FROM books').fetchall()
    con.close()
    books = [{'title': r[0], 'price': r[1], 'arrival_day': r[2]} for r in rows]
    return render_template('index.html', books=books)

@app.route('/form')
def form():
    return render_template('form.html')

@app.route('/register', methods=['POST'])
def register():
    title = request.form['title']
    price = request.form['price']
    arrival_day = request.form['arrival_day']

    con = sqlite3.connect(DATABASE)
    con.execute('INSERT INTO books VALUES(?, ?, ?)', (title, price, arrival_day))
    con.commit()
    con.close()
    return redirect(url_for('index'))
