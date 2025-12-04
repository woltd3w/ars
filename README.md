# 🎵 Audio Recognition Tool

Narzędzie do sprawdzania czy Twoje beaty zostały wykorzystane bez zgody. Aplikacja wykorzystuje AcoustID API do identyfikacji audio i wykrywania plagiatów.

## ✨ Funkcjonalności

- 🎧 **Upload plików audio** - obsługuje MP3, WAV, M4A, AAC (max 50MB)
- 📺 **Analiza YouTube** - sprawdzanie filmów YouTube
- 🔍 **Identyfikacja AcoustID** - porównanie z ogromną bazą danych audio
- 📊 **Szczegółowe wyniki** - pokazuje podobieństwa z linkami do Spotify/YouTube
- 💯 **Procent podobieństwa** - wskaźnik jak bardzo podobne jest audio

## 🚀 Instalacja i uruchomienie

### Opcja 1: Lokalna instalacja (zalecane)

1. **Sklonuj repozytorium**
```bash
git clone <repository-url>
cd audio-recognition-tool
```

2. **Uruchom setup**
```bash
chmod +x setup.sh
./setup.sh
```

3. **Aktywuj środowisko i uruchom**
```bash
source venv/bin/activate
python app.py
```

4. **Otwórz w przeglądarce**
```
http://localhost:5000
```

### Opcja 2: Docker

1. **Zbuduj obraz**
```bash
docker build -t audio-recognition-tool .
```

2. **Uruchom kontener**
```bash
docker run -p 5000:5000 -v $(pwd)/uploads:/app/uploads -v $(pwd)/temp:/app/temp audio-recognition-tool
```

3. **Otwórz w przeglądarce**
```
http://localhost:5000
```

### Opcja 3: Wdrożenie na serwer (Heroku/Railway/VPS)

#### Heroku:
```bash
# Zaloguj się do Heroku
heroku login

# Utwórz aplikację
heroku create your-audio-recognition-app

# Dodaj buildpack Python
heroku buildpacks:set heroku/python

# Wdróż kod
git push heroku main

# Uruchom aplikację
heroku ps:scale web=1
```

#### Railway:
```bash
# Zainstaluj Railway CLI
npm install -g @railway/cli

# Zaloguj się
railway login

# Utwórz projekt
railway init

# Wdróż
railway up
```

## 🎯 Jak używać

### Upload pliku audio:
1. Przeciągnij plik audio do strefy drop lub kliknij "przeglądaj"
2. Poczekaj na analizę (może potrwać 1-3 minuty)
3. Zobacz wyniki z listą podobieństw

### Analiza YouTube:
1. Wklej link do filmu YouTube
2. Kliknij "Analizuj YouTube"
3. Aplikacja pobierze audio i je przeanalizuje

### Interpretacja wyników:
- **🟢 Wysokie podobieństwo (80%+)** - prawdopodobnie ten sam utwór
- **🟡 Średnie podobieństwo (50-80%)** - możliwe podobieństwo
- **🔴 Niskie podobieństwo (<50%)** - słabe podobieństwo

## 🔧 Konfiguracja

### Klucz API AcoustID
Aplikacja używa klucza API: `KPS5wdkK4r`

**Zwiększenie limitów API:**
1. Utwórz konto na https://acoustid.org/
2. Uzyskaj własny klucz API
3. Zmień wartość w `app.py`:
```python
ACOUSTID_API_KEY = 'twój_now_klucz'
```

### Limity:
- **Rozmiar pliku:** 50MB
- **Formaty:** MP3, WAV, M4A, AAC
- **API Rate Limiting:** 1000 requests/dzień (darmowy plan)

## 🏗️ Architektura

```
├── app.py                 # Flask backend
├── templates/
│   └── index.html         # Frontend HTML
├── static/
│   ├── css/style.css      # Style
│   └── js/app.js         # JavaScript
├── uploads/               # Folder uploadów
├── temp/                  # Folder plików tymczasowych
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
└── setup.sh              # Setup script
```

## 🔍 Jak działa

1. **Upload/URL Input** - Użytkownik przesyła plik lub link
2. **Audio Processing** - Ekstrakcja fingerprintu z audio
3. **AcoustID Query** - Wysłanie fingerprintu do AcoustID API
4. **Results Analysis** - Analiza i wyświetlenie wyników
5. **External Links** - Linki do Spotify/YouTube

## 🛠️ Rozwiązywanie problemów

### Błąd "Module not found":
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Błąd z yt-dlp:
```bash
pip install yt-dlp --upgrade
```

### Problemy z audio:
- Upewnij się, że ffmpeg jest zainstalowany
- Sprawdź format pliku (MP3/WAV/M4A/AAC)
- Sprawdź jakość audio (min. 44.1kHz)

### Problemy z AcoustID:
- Sprawdź połączenie internetowe
- Sprawdź limity API
- Upewnij się, że klucz API jest poprawny

## 📊 Przykładowe wyniki

```json
{
  "original_file": "my_beat.mp3",
  "similarity_found": true,
  "matches": [
    {
      "title": "Popular Song",
      "artist": "Famous Artist",
      "confidence": 95.5,
      "youtube_search": "https://youtube.com/search?...",
      "spotify_search": "https://spotify.com/search?..."
    }
  ]
}
```

## 🔐 Bezpieczeństwo

- Pliki są automatycznie usuwane po analizie
- Brak przechowywania audio w bazie danych
- HTTPS wymagane w produkcji
- Walidacja wszystkich inputów

## 📈 Przyszłe funkcje

- [ ] Batch processing wielu plików
- [ ] History zapis wyników
- [ ] Email notifications
- [ ] API endpoints dla integracji
- [ ] Mobile app
- [ ] Advanced similarity algorithms

## 📞 Wsparcie

W przypadku problemów:
1. Sprawdź logs w konsoli
2. Upewnij się, że wszystkie zależności są zainstalowane
3. Sprawdź konfigurację API AcoustID

## 📄 Licencja

MIT License - używaj swobodnie dla celów komercyjnych i niekomercyjnych.

---

**Stworzone przez MiniMax Agent** 🤖