from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('coffee.db')
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS coffee(
            id INTEGER PRIMARY KEY,
            name TEXT,
            votes INTEGER
        )
    ''')

    c.execute("SELECT COUNT(*) FROM coffee")
    count = c.fetchone()[0]

    if count == 0:
        coffees = [
            ("Espresso",0),
            ("Cappuccino",0),
            ("Latte",0)
        ]
        c.executemany(
            "INSERT INTO coffee(name,votes) VALUES(?,?)",
            coffees
        )

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    conn = sqlite3.connect('coffee.db')
    c = conn.cursor()

    c.execute("SELECT * FROM coffee")
    coffees = c.fetchall()

    conn.close()

    return render_template(
        'index.html',
        coffees=coffees
    )

@app.route('/vote/<int:id>')
def vote(id):
    conn = sqlite3.connect('coffee.db')
    c = conn.cursor()

    c.execute(
        "UPDATE coffee SET votes=votes+1 WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)