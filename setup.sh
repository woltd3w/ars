#!/bin/bash

# Audio Recognition Tool - Setup i uruchomienie

echo "🎵 Audio Recognition Tool - Konfiguracja"

# Sprawdź czy Python jest zainstalowany
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 nie jest zainstalowany!"
    exit 1
fi

# Sprawdź czy pip jest zainstalowany
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 nie jest zainstalowany!"
    exit 1
fi

# Utwórz virtual environment
echo "🔧 Tworzenie środowiska wirtualnego..."
python3 -m venv venv

# Aktywuj virtual environment
echo "🔧 Aktywacja środowiska wirtualnego..."
source venv/bin/activate

# Instaluj zależności
echo "📦 Instalacja zależności..."
pip install -r requirements.txt

# Sprawdź czy yt-dlp jest zainstalowany
if ! command -v yt-dlp &> /dev/null; then
    echo "📥 Instalacja yt-dlp..."
    pip install yt-dlp
fi

# Utwórz foldery jeśli nie istnieją
mkdir -p uploads temp

echo "✅ Setup zakończony pomyślnie!"
echo ""
echo "🚀 Aby uruchomić aplikację:"
echo "   source venv/bin/activate"
echo "   python app.py"
echo ""
echo "🌐 Aplikacja będzie dostępna pod adresem: http://localhost:5000"
echo ""
echo "📝 UWAGA: Do pełnego działania potrzebny jest klucz API AcoustID"
echo "   Klucz jest już skonfigurowany w kodzie: KPS5wdkK4r"