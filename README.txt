PÁGINA WEB - DOCUMENTO PDF
El PDF está incluido en static/docs y se muestra en el visor de la página.

EJECUCIÓN LOCAL (macOS):
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
Abrir http://127.0.0.1:5003

RENDER:
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app

IMPORTANTE: sube la carpeta static/docs junto con el resto del proyecto a GitHub.
