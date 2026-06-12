from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

API_KEY = 's8otICIP1MzXUTybhVJIxtmZPBh57wzB6tyf3AR0'

@app.route('/')
def home():
    data = request.args.get('data_escolhida', '1998-05-27')
    url = f'https://api.nasa.gov/planetary/apod?api_key={API_KEY}&date={data}'
    resultado = requests.get(url)
    dados_nasa = resultado.json()
    return render_template('nasa.html', info=dados_nasa, data_atual=data)

@app.route('/api/apod')
def api_apod():
    data = request.args.get('data', '1998-05-27')
    url = f'https://api.nasa.gov/planetary/apod?api_key={API_KEY}&date={data}'
    resultado = requests.get(url)
    return jsonify(resultado.json())

if __name__ == '__main__':
    app.run(debug=True)
