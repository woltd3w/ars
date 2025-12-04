FROM python:3.11-slim

# Instalacja systemowych zależności
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libsndfile1 \
    libsndfile1-dev \
    portaudio19-dev \
    python3-pyaudio \
    && rm -rf /var/lib/apt/lists/*

# Ustawienie working directory
WORKDIR /app

# Kopiowanie plików zależności
COPY requirements.txt .

# Instalacja Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Kopiowanie kodu aplikacji
COPY . .

# Tworzenie folderów
RUN mkdir -p uploads temp

# Ustawienie zmiennych środowiskowych
ENV PYTHONUNBUFFERED=1
ENV FLASK_APP=app.py
ENV FLASK_ENV=production

# Port na którym działa aplikacja
EXPOSE 5000

# Uruchomienie aplikacji
CMD ["python", "app.py"]