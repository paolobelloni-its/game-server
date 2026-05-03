from flask import Flask, request, jsonify

app = Flask(__name__)

QUESTION = {
    "text": "A quale livello OSI lavora hypervisor per creare la rete delle VM?",
    "options": ["L1 - fisico", "L2 - ethernet", "L3 - IP", "L4 - UDP/TCP"],
    "correct": 1
}

# lista in ordine di arrivo: [(nome, esito)]
arrivals = []

@app.route("/")
def dashboard():
    winner = arrivals[0][0] if arrivals else "Nessuno"

    lista = "<ol>"
    for nome, esito in arrivals:
        lista += f"<li>{nome} – {esito}</li>"
    lista += "</ol>" if arrivals else "<p>Nessuna risposta ricevuta</p>"

    return f"""
    <h1>QUIZ SERVER</h1>
    <p><b>Domanda:</b> {QUESTION['text']}</p>
    <p><b>Vincitore:</b> {winner}</p>
    <h2>Ordine di arrivo concorrenti</h2>
    {lista}
    <p><i>Aggiorna la pagina del browser</i></p>
    """

@app.route("/question")
def question():
    return jsonify(QUESTION)

@app.route("/answer", methods=["POST"])
def answer():
    data = request.json
    concorrente = data["student"]
    risposta = data["answer"]

    # evita doppie risposte dallo stesso concorrente
    if concorrente in [c[0] for c in arrivals]:
        return jsonify(result="already_answered")

    if risposta == QUESTION["correct"]:
        arrivals.append((concorrente, "CORRETTA ✅"))
        return jsonify(result="win" if len(arrivals) == 1 else "correct")
    else:
        arrivals.append((concorrente, "SBAGLIATA ❌"))
        return jsonify(result="wrong")

app.run(host="0.0.0.0", port=5000)