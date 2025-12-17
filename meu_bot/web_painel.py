from flask import Flask, render_template, request, redirect, session
from database import get_connection, init_db
from config import ADMIN_USER, ADMIN_PASS


app = Flask(__name__)
app.secret_key = "chave_super_secreta"


init_db()


@app.route('/', methods=['GET', 'POST'])
def login():
if request.method == 'POST':
if request.form['user'] == ADMIN_USER and request.form['pass'] == ADMIN_PASS:
session['logado'] = True
return redirect('/dashboard')
return render_template('login.html')


@app.route('/dashboard')
def dashboard():
if not session.get('logado'):
return redirect('/')
conn = get_connection()
cur = conn.cursor()
total = cur.execute("SELECT COUNT(*) FROM grupos WHERE ativo=1").fetchone()[0]
return render_template('dashboard.html', total=total)


@app.route('/logout')
def logout():
session.clear()
return redirect('/')


if __name__ == '__main__':
app.run(debug=True)