from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

aviso = [
    {
        "endereços para api: http://127.0.0.1:5000/api/me, http://127.0.0.1:5000/api/status"
    }
]

me = [
    {"id": 1, 
    "email": "marcondesfreitas@gmai.com", 
    "curso": "sistemas de informação", 
    "interesse": "pagar minhas contas"
    },
]

@app.route('/')
def home():
    return jsonify()


@app.route('/api/me', methods=['GET'])
def get_pessoa():
    return jsonify(me)

@app.route('/api/me', methods=['POST'])
def criar_pessoa():
    data = request.get_json()

    nova_me = {
        "id": len(me) + 1, 
        "email": data.get("email", "sem_email"),
        "curso": data.get("curso", "sem_curso"),
        "interesse": data.get("interesse", "sem_interesse")
    }

    me.append(nova_me)

    return jsonify(nova_me), 201

@app.route('/api/status', methods=['GET'])
def status():
    status_info = {
        "status": "ok",
        "message": "O servidor está funcionando normalmente",
        "version": "1.0.0",
        "uptime": "24 horas"
    }
    return jsonify(status_info)  

if __name__ == '__main__':
    app.run(debug=True)
