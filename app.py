from flask import Flask, request, jsonify, render_template, send_from_directory
import os
import uuid
import json
import subprocess
import tempfile
import shutil
from urllib.parse import urlparse, parse_qs
import requests
import librosa
import numpy as np
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Konfiguracja
UPLOAD_FOLDER = 'uploads'
TEMP_FOLDER = 'temp'
ALLOWED_EXTENSIONS = {'wav', 'mp3', 'm4a', 'aac'}
ACOUSTID_API_KEY = 'KPS5wdkK4r'
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

# Tworzenie folderów
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(TEMP_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def is_youtube_url(url):
    """Sprawdza czy URL to YouTube link"""
    youtube_domains = ['youtube.com', 'www.youtube.com', 'youtu.be', 'm.youtube.com']
    try:
        parsed = urlparse(url)
        return parsed.netloc in youtube_domains
    except:
        return False

def download_youtube_audio(url, output_path):
    """Pobiera audio z YouTube używając yt-dlp"""
    try:
        # Dodanie ytdl do PATH jeśli nie ma
        cmd = [
            'yt-dlp',
            '--extract-audio',
            '--audio-format', 'mp3',
            '--audio-quality', '0',
            '-o', output_path,
            url
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            return True, "Audio pobrane pomyślnie"
        else:
            return False, f"Błąd pobierania: {result.stderr}"
    except subprocess.TimeoutExpired:
        return False, "Timeout - video zbyt długie"
    except Exception as e:
        return False, f"Błąd: {str(e)}"

def extract_acoustid_fingerprint(file_path):
    """Wyciąga fingerprint audio dla AcoustID"""
    try:
        # Używamy librosa do analizy audio
        y, sr = librosa.load(file_path, sr=44100)
        
        # Obliczamy chroma features
        chroma = librosa.feature.chroma_stft(y=y, sr=sr)
        
        # Flatten i tworzymy string fingerprint
        chroma_flat = chroma.flatten()
        fingerprint = ''.join([str(int(x * 1000)) for x in chroma_flat])
        
        return fingerprint
    except Exception as e:
        print(f"Błąd ekstrakcji fingerprint: {e}")
        return None

def query_acoustid(fingerprint):
    """Wysyła zapytanie do AcoustID API"""
    try:
        url = "http://api.acoustid.org/v2/lookup"
        params = {
            'client': ACOUSTID_API_KEY,
            'meta': 'recordings',
            'format': 'json',
            'fingerprint': fingerprint
        }
        
        response = requests.get(url, params=params, timeout=30)
        data = response.json()
        
        if response.status_code == 200 and 'results' in data:
            return data['results']
        else:
            return []
    except Exception as e:
        print(f"Błąd zapytania AcoustID: {e}")
        return []

def analyze_audio_similarity(fingerprint1, fingerprint2):
    """Analizuje podobieństwo między dwoma fingerprintami"""
    if not fingerprint1 or not fingerprint2:
        return 0
    
    # Prosty algorytm porównujący similarity
    # W rzeczywistości można by użyć bardziej zaawansowanych metod
    matches = sum(1 for a, b in zip(fingerprint1, fingerprint2) if a == b)
    total = min(len(fingerprint1), len(fingerprint2))
    
    return (matches / total) * 100 if total > 0 else 0

@app.route('/')
def index():
    """Strona główna z interfejsem uploadu"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Obsługa uploadu pliku lub URL YouTube"""
    try:
        # Sprawdzamy czy to file upload czy URL
        if 'file' in request.files:
            file = request.files['file']
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                file_id = str(uuid.uuid4())
                file_path = os.path.join(UPLOAD_FOLDER, f"{file_id}_{filename}")
                file.save(file_path)
                
                # Analizujemy plik
                results = analyze_audio_file(file_path, file.filename)
                return jsonify(results)
            else:
                return jsonify({'error': 'Nieprawidłowy format pliku'}), 400
                
        elif 'youtube_url' in request.form:
            url = request.form['youtube_url']
            if is_youtube_url(url):
                file_id = str(uuid.uuid4())
                output_path = os.path.join(TEMP_FOLDER, f"{file_id}_%(title)s.%(ext)s")
                
                success, message = download_youtube_audio(url, output_path)
                if success:
                    # Znajdź pobrany plik
                    downloaded_files = [f for f in os.listdir(TEMP_FOLDER) if f.startswith(file_id)]
                    if downloaded_files:
                        downloaded_path = os.path.join(TEMP_FOLDER, downloaded_files[0])
                        results = analyze_audio_file(downloaded_path, "YouTube Audio")
                        return jsonify(results)
                    else:
                        return jsonify({'error': 'Nie znaleziono pobranego pliku'}), 500
                else:
                    return jsonify({'error': message}), 500
            else:
                return jsonify({'error': 'Nieprawidłowy URL YouTube'}), 400
        else:
            return jsonify({'error': 'Brak pliku lub URL'}), 400
            
    except Exception as e:
        return jsonify({'error': f'Błąd serwera: {str(e)}'}), 500

def analyze_audio_file(file_path, original_name):
    """Analizuje plik audio i wyszukuje podobieństwa"""
    try:
        # Wyciągamy fingerprint
        fingerprint = extract_acoustid_fingerprint(file_path)
        if not fingerprint:
            return {'error': 'Nie można wyciągnąć fingerprint z pliku'}
        
        # Wysyłamy zapytanie do AcoustID
        acoustid_results = query_acoustid(fingerprint)
        
        results = {
            'original_file': original_name,
            'fingerprint': fingerprint,
            'matches': [],
            'similarity_found': False
        }
        
        # Przetwarzamy wyniki AcoustID
        for result in acoustid_results:
            if 'recordings' in result:
                for recording in result['recordings']:
                    match_info = {
                        'title': recording.get('title', 'Nieznany tytuł'),
                        'artist': recording.get('artist', 'Nieznany artysta'),
                        'album': recording.get('album', ''),
                        'duration': recording.get('duration', 0),
                        'release_date': recording.get('release_date', ''),
                        'youtube_search': f"https://www.youtube.com/results?search_query={recording.get('artist', '')} {recording.get('title', '')}",
                        'spotify_search': f"https://open.spotify.com/search/{recording.get('artist', '')} {recording.get('title', '')}",
                        'confidence': result.get('score', 0) * 100
                    }
                    results['matches'].append(match_info)
        
        # Sortujemy według confidence
        results['matches'].sort(key=lambda x: x['confidence'], reverse=True)
        
        if results['matches']:
            results['similarity_found'] = True
            results['top_matches'] = results['matches'][:5]  # Top 5 matchy
        
        # Czyścimy plik tymczasowy
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except:
            pass
            
        return results
        
    except Exception as e:
        return {'error': f'Błąd analizy: {str(e)}'}

@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'OK', 'message': 'Audio Recognition API działa'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)