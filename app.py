import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mail import Mail, Message
from werkzeug.utils import secure_filename
from dotenv import load_dotenv  # opcional (ver sección .env)

# Si usás .env en desarrollo:
load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret")  # cambiar en prod

# Leer credenciales desde variables de entorno
app.config['MAIL_SERVER'] = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.environ.get('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = os.environ.get('MAIL_USE_TLS', 'True') == 'True'
app.config['MAIL_USE_SSL'] = os.environ.get('MAIL_USE_SSL', 'False') == 'True'
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME')      # OBLIGATORIO
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD')      # OBLIGATORIO
app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('MAIL_DEFAULT_SENDER', app.config['MAIL_USERNAME'])

# Validación básica: evita iniciar sin credenciales
if not app.config['MAIL_USERNAME'] or not app.config['MAIL_PASSWORD']:
    raise RuntimeError("Faltan MAIL_USERNAME / MAIL_PASSWORD en las variables de entorno")

mail = Mail(app)

# Carpeta para guardar temporales
UPLOAD_FOLDER = os.path.join(os.getcwd(), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def home():
    return redirect(url_for('indice'))

@app.route('/indice')
def indice():
    info_evento = {
        1: {
            "nombre": "Rally MTB 2025",
            "organizador": "Club Social y Deportivo Unidos por el Deporte",
            "descripcion": "El Rally MTB 2025 es una competencia rural que combina desafío, naturaleza y deporte. Con salida y llegada en la Plaza Independencia de Tandil, los corredores podrán elegir entre dos recorridos: 30 km para quienes buscan una experiencia más accesible y 80 km para los más exigentes. El evento contará con puestos de hidratación, asistencia mecánica y el apoyo de importantes auspiciantes.",
            "fecha": "24 de Octubre de 2025",
            "horario": "8am",
            "lugar": "Tandil, Buenos Aires",
            "tipo_carrera": "MTB rural",
            "modalidad_costo": {
                1: {
                    "nombre": "Carrera Corta (30km)", 
                    "valor": "20000",
                    "mapa": "https://www.google.com/maps/d/u/0/embed?mid=1xpW_1eabrmUUEsXlUfexUuOph5ysYGs&ehbc=2E312F&noprof=1",
                    "puntos_hidratacion": ["Km 10: Cruce el gallo", "Km 20: Pretrocom"],
                    "descripcion": "El recorrido parte desde la Plaza Independencia de Tandil, atravesando caminos rurales hasta llegar al Cruce El Gallo (Km 10) "
                                    "y al punto de hidratación en Pretrocom (Km 20). Finalmente, retorna hacia la ciudad, concluyendo en la Plaza Independencia."
                },
                2: {
                    "nombre": "Carrera Larga (80km)", 
                    "valor": "30000",
                    "mapa": "https://www.google.com/maps/d/u/0/embed?mid=1jeX1lhPEQqMFjwkKjUQ7ScBCEjzyWLU&ehbc=2E312F&noprof=1",
                    "puntos_hidratacion": [
                        "Km 10: EDT Tandil",
                        "Km 22: Escuela Nº18",
                        "Km 40: Ruta 74",
                        "Km 55: Desvio Aguirre",
                        "Km 65: Paraje/El Cruce"
                    ],
                    "descripcion": "El recorrido comienza en la Plaza Independencia de Tandil y se adentra en caminos rurales."
                                    "Los puntos de referencia más destacados son el EDT Tandil (Km 10), la Escuela Nº18 (Km 22)," 
                                    "el cruce con la Ruta 74 (Km 40), el Desvío Aguirre (Km 55) y el Paraje El Cruce (Km 65)."
                                    "La carrera finaliza nuevamente en la Plaza Independencia."
                },  
            },
            "Auspiciantes": [
                {
                    "nombre": "Venzo",
                    "logo": "images/venzo.png"
                },
                {
                    "nombre": "Shimano",
                    "logo": "images/shimano.png"
                },
                {
                    "nombre": "Red Bull",
                    "logo": "images/redbull.png"
                },
                {   
                    "nombre": "Dinamo",
                    "logo": "images/dinamo.png"
                }
            ],
            "Kit_participante": [
                "Remera técnica oficial del evento",
                "Número de corredor",
                "Medalla finisher",
                "Asistencia mecánica en ruta",
                "Puntos de hidratación y avituallamiento",
                "Seguro de accidentes",
                "Regalo de los auspiciantes",
                "Sorteos y premios al finalizar la carrera"
            ],
            "Documentos": {
                "deslinde": "static/docs/deslinde.pdf",
                "reglamento": "static/docs/reglamento.pdf",
                "inscripcion": "/formulario"  # enlace interno a tu ruta Flask
            }
        }
    }

    return render_template('index.html', info_evento=info_evento)


@app.route('/formulario')
def formulario():
    return render_template('registration.html')

@app.route('/inscripcion', methods=['POST'])
def inscripcion():
    nombre = request.form['nombre']
    apellido = request.form['apellido']
    dni = request.form['dni']
    telefono = request.form['telefono']
    email = request.form['email']
    fecha_nacimiento = request.form['fecha_nacimiento']
    modalidad = request.form['modalidad']

    body = f"""
    Nueva inscripción Rally MTB 2025:

    Nombre: {nombre}
    Apellido: {apellido}
    DNI: {dni}
    Teléfono: {telefono}
    Email: {email}
    Fecha de Nacimiento: {fecha_nacimiento}
    Modalidad: {modalidad}
    """

    # Archivos PDF
    deslinde = request.files.get('deslinde')
    comprobante = request.files.get('comprobante')

    try:
        msg = Message("Nueva inscripción Rally MTB 2025",
                      recipients=["farce@fi.uba.ar"])
        msg.body = body

        for file in [deslinde, comprobante]:
            if file and file.filename.endswith(".pdf"):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)

                with open(filepath, "rb") as f:
                    msg.attach(filename, "application/pdf", f.read())

        mail.send(msg)
        flash("Inscripción enviada correctamente ✅", "success")
    except Exception as e:
        flash(f"Error al enviar el correo: {str(e)}", "danger")

    return redirect(url_for('formulario'))


if __name__ == '__main__':
    app.run("localhost", port=5002, debug=True)
