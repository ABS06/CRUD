from flask import Flask, jsonify, request

app = Flask(__name__)

# Base de datos simulada
personas = []

# ------------------------------------------
# Ruta: AGREGAR (POST)
# ------------------------------------------
@app.route("/personas", methods=["POST"])
def agregar_persona():
    data = request.json
    nueva_persona = {
        "id": data["id"],
        "nombre": data["nombre"],
        "edad": data["edad"]
    }
    personas.append(nueva_persona)
    return jsonify({"mensaje": "Persona agregada", "persona": nueva_persona}), 201


# ------------------------------------------
# Ruta: BUSCAR (GET)
# ------------------------------------------
@app.route("/personas/<int:id>", methods=["GET"])
def buscar_persona(id):
    for persona in personas:
        if persona["id"] == id:
            return jsonify(persona)
    return jsonify({"error": "Persona no encontrada"}), 404


# ------------------------------------------
# Ruta: LISTAR TODAS (GET)
# ------------------------------------------
@app.route("/personas", methods=["GET"])
def listar_personas():
    return jsonify(personas)


# ------------------------------------------
# Ruta: ACTUALIZAR (PUT)
# ------------------------------------------
@app.route("/personas/<int:id>", methods=["PUT"])
def actualizar_persona(id):
    data = request.json
    for persona in personas:
        if persona["id"] == id:
            persona["nombre"] = data.get("nombre", persona["nombre"])
            persona["edad"] = data.get("edad", persona["edad"])
            return jsonify({"mensaje": "Persona actualizada", "persona": persona})
    return jsonify({"error": "Persona no encontrada"}), 404


# ------------------------------------------
# Ruta: ELIMINAR (DELETE)
# ------------------------------------------
@app.route("/personas/<int:id>", methods=["DELETE"])
def eliminar_persona(id):
    global personas
    personas = [p for p in personas if p["id"] != id]
    return jsonify({"mensaje": f"Persona con ID {id} eliminada, si existía."})


# ------------------------------------------
# Iniciar servidor
# ------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
