#!/usr/bin/env python3
"""
SZYBKIE URUCHOMIENIE LOKALNEGO PUBLICZNEGO SERWERA
Ten skrypt uruchamia aplikację i tworzy publiczny dostęp
"""

import subprocess
import threading
import time
import webbrowser
import os
import signal
import sys

def run_app():
    """Uruchom aplikację audio recognition"""
    print("🚀 Uruchamianie aplikacji Audio Recognition Tool...")
    subprocess.run(["python", "app.py"])

def run_localtunnel():
    """Uruchom publiczny tunel przez localtunnel"""
    print("🔗 Uruchamianie publicznego tunelu...")
    try:
        subprocess.run(["npx", "localtunnel", "--port", "5000"])
    except KeyboardInterrupt:
        print("\n🛑 Zatrzymywanie...")
        sys.exit(0)

def main():
    print("🎵 AUDIO RECOGNITION TOOL - PUBLICZNY SERWER")
    print("=" * 50)
    
    print("📝 INSTRUKCJE:")
    print("1. Uruchom ten skrypt")
    print("2. Poczekaj na załadowanie (~30 sekund)")
    print("3. Skopiuj publiczny URL")
    print("4. Otwórz w przeglądarce")
    print("5. Ctrl+C aby zatrzymać")
    print()
    
    # Sprawdź czy pliki istnieją
    required_files = ["app.py", "templates/index.html", "static/css/style.css"]
    for file in required_files:
        if not os.path.exists(file):
            print(f"❌ Brakuje pliku: {file}")
            return False
    
    try:
        print("🔄 Uruchamianie aplikacji i tunelu...")
        print()
        
        # Uruchom aplikację w osobnym wątku
        app_thread = threading.Thread(target=run_app, daemon=True)
        app_thread.start()
        
        # Poczekaj na załadowanie aplikacji
        print("⏳ Czekam na załadowanie aplikacji...")
        time.sleep(10)
        
        # Uruchom localtunnel
        print("🌐 Uruchamianie publicznego tunelu...")
        print("📌 POBIERZ PUBLICZNY URL Z OUTPUTU PONIŻEJ!")
        print("=" * 50)
        
        run_localtunnel()
        
    except KeyboardInterrupt:
        print("\n🛑 Zatrzymywanie serwera...")
        return True
    
    except Exception as e:
        print(f"❌ Błąd: {e}")
        print("\n💡 ALTERNATYWNE METODY WDROŻENIA:")
        print("   - Railway: railway login && railway init && railway up")
        print("   - Vercel: npm i -g vercel && vercel")
        print("   - Heroku: heroku create && git push heroku main")
        return False

if __name__ == "__main__":
    main()