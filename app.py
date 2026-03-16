from flask import Flask, render_template
import webbrowser
from threading import Timer
import os

# Inicializamos la aplicación Flask
app = Flask(__name__)

# --- RUTAS DE LA APLICACIÓN ---

# Ruta principal (Inicio)
@app.route('/')
def home():
    """Renderiza la página principal."""
    return render_template('index.html')

# Ruta para "Nosotros"
@app.route('/about')
def about():
    """Renderiza la página de información de la empresa."""
    return render_template('about.html')

# Ruta para "Servicios"
@app.route('/services')
def services():
    """Renderiza la página detallada de servicios."""
    return render_template('services.html')

# Ruta para "Contacto"
@app.route('/contact')
def contact():
    """Renderiza la página del formulario de contacto."""
    return render_template('contact.html')

# --- MANEJO DE ERRORES ---
@app.errorhandler(404)
def page_not_found(e):
    """Maneja el error 404 devolviendo al inicio."""
    return render_template('index.html'), 404

# --- FUNCIÓN PARA ABRIR EL NAVEGADOR ---
def open_browser():
    """Abre el navegador web predeterminado en la dirección local."""
    webbrowser.open_new('http://127.0.0.1:5000/')

# --- EJECUCIÓN DEL SERVIDOR ---
if __name__ == '__main__':
    # Flask con debug=True ejecuta el código dos veces (una para monitorear cambios y otra para el servidor).
    # Esta validación evita que se te abran dos pestañas en el navegador al mismo tiempo.
    if os.environ.get('WERKZEUG_RUN_MAIN') == 'true':
        # Espera 1.5 segundos a que Flask encienda y luego abre el navegador
        Timer(1.5, open_browser).start()
        
    app.run(host='0.0.0.0', port=5000, debug=True)
    