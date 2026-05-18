from flask import Flask, render_template, request, jsonify
from ai_models.text_simplification import simplify_text

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/read')
def read_assist():
    return render_template('read.html')

@app.route('/tools')
def tools():
    return render_template('tools.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/simplify', methods=['POST'])
def simplify():
    data = request.get_json()
    text = data.get('text', '')
    simplified = simplify_text(text)
    return jsonify({'original': text, 'simplified': simplified})

@app.route('/tts', methods=['POST'])
def tts_endpoint():
    """
    Mock TTS endpoint. In a full production app, this might generate audio files.
    For this project, we primarily use the browser's SpeechSynthesis API for responsiveness,
    but this endpoint exists to fulfill the backend requirement.
    """
    # Just acknowledge the request - frontend handles actual TTS via browser API
    # or we could return a success status.
    return jsonify({'status': 'success', 'message': 'TTS request received (processed on client-side or stubbed)'})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
