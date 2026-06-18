from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"mensaje": "¡Hola! Mi API de Flask está funcionando en Vercel."})

@app.route('/api/data')
def get_data():
    return jsonify({"data": [1, 2, 3, 4, 5]})

# Esto es necesario para correrlo localmente, pero Vercel lo ignorará en producción
if __name__ == '__main__':
    app.run(debug=True)