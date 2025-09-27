from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)  # Línea obligatoria


@app.route('/')
def home():
    return redirect(url_for('indice'))

@app.route('/indice')
def indice():
    return render_template('index.html')

@app.route('/formulario')
def formulario():
    return render_template('registration.html')


if __name__ == '__main__':
    app.run("localhost", port=5002, debug=True)
