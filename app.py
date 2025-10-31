from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

@app.route('/')
def index():
    return open('index.html').read()

@app.route('/count', methods=['POST'])
def count():
    data = request.get_json()
    r = requests.post('http://backend-service:5678/count', json=data)
    return jsonify(r.json())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
