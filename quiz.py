from flask import Flask, request, render_template_string
from datetime import datetime
import csv
import os

app = Flask(__name__)
LOGFILE = "quiz_log.csv"

# Asegurar que el CSV existe y tenga encabezados
if not os.path.exists(LOGFILE):
    with open(LOGFILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp","nombre","ip","respuesta"])

@app.route("/", methods=["GET", "POST"])
def quiz():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        respuesta = request.form.get("respuesta")
        ip = request.remote_addr
        ts = datetime.now().isoformat()

        # Guardar datos
        with open(LOGFILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([ts, nombre, ip, respuesta])

        return render_template_string("""
            <h2>¡Gracias {{nombre}}!</h2>
            <p>Tu respuesta fue: <strong>{{respuesta}}</strong></p>
            <p>✅ Respuesta registrada correctamente.</p>
        """, nombre=nombre, respuesta=respuesta)

    # Página del quiz (lo que los compañeros verán)
    return render_template_string("""
        <h1>🎮⚾ Mini Quiz: ¿A qué equipo de béisbol apoyas?</h1>
        <form method="post">
            <label>Tu nombre:</label><br>
            <input name="nombre" required><br><br>

            <label>Pregunta: ¿A qué equipo de béisbol apoyas?</label><br>
            <input type="radio" name="respuesta" value="Licey">Licey 🐅<br>
            <input type="radio" name="respuesta" value="Águilas"> Águilas🦅<br>
            <input type="radio" name="respuesta" value="Escogido"> Escogido 🦁<br><br>
             <input type="radio" name="respuesta" value="Estrellas"> Estrellas 🐘<br>
             <input type="radio" name="respuesta" value="Toros">  Toros 🐂<br>
             <input type="radio" name="respuesta" value="Gigantes"> Gigantes 🐎<br>


            <button type="submit">Enviar respuesta</button>
        </form>
    """)
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)(debug=True)