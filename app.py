from flask import Flask, render_template
from config import Config

app = Flask(__name__)
app.config.from_object(Config)


@app.route('/')
def login():
    return render_template('login.html')


@app.route('/vender')
def vender():
    return render_template('vender.html')


@app.route('/arqueo')
def arqueo():
    return render_template('arqueo.html')


@app.route('/admin')
def admin():
    return render_template('admin.html')


if __name__ == '__main__':
    app.run(debug=True)
