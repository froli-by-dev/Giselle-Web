import os
from pathlib import Path
from flask import Flask, render_template, send_from_directory, abort

ROOT = Path(__file__).resolve().parent
PDF_DIR = ROOT / 'static' / 'docs'
PDF_NAME = 'Integradora_de_Precalculo.pdf'
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/documento')
def documento():
    if not (PDF_DIR / PDF_NAME).is_file():
        abort(404)
    return send_from_directory(PDF_DIR, PDF_NAME, as_attachment=False)

@app.route('/descargar')
def descargar():
    if not (PDF_DIR / PDF_NAME).is_file():
        abort(404)
    return send_from_directory(PDF_DIR, PDF_NAME, as_attachment=True, download_name=PDF_NAME)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5003)), debug=True)
