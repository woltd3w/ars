#!/usr/bin/env python3

import subprocess
import sys
import os

def run_command(cmd):
    """Uruchom komendę i zwróć wynik"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout.strip(), result.stderr.strip()
    except Exception as e:
        return False, "", str(e)

def main():
    print("🎵 Audio Recognition Tool - Setup i instalacja")
    
    # Sprawdź Python
    success, output, error = run_command("python3 --version")
    if success:
        print(f"✅ Python 3: {output}")
    else:
        print(f"❌ Python 3 nie znaleziony: {error}")
        return False
    
    # Sprawdź pip
    success, output, error = run_command("python3 -m pip --version")
    if success:
        print(f"✅ pip: {output}")
    else:
        print(f"❌ pip nie znaleziony: {error}")
        return False
    
    # Utwórz virtual environment
    print("\n🔧 Tworzenie środowiska wirtualnego...")
    success, output, error = run_command("python3 -m venv venv")
    if success:
        print("✅ Środowisko wirtualne utworzone")
    else:
        print(f"❌ Błąd tworzenia venv: {error}")
        return False
    
    # Instaluj zależności
    print("\n📦 Instalacja zależności...")
    pip_cmd = "venv/bin/pip install -r requirements.txt"
    success, output, error = run_command(pip_cmd)
    
    if success:
        print("✅ Zależności zainstalowane")
    else:
        print(f"❌ Błąd instalacji: {error}")
        print("Próbuję instalację globalną...")
        
        # Fallback: global installation
        success, output, error = run_command("python3 -m pip install -r requirements.txt")
        if success:
            print("✅ Zależności zainstalowane globalnie")
        else:
            print(f"❌ Błąd instalacji globalnej: {error}")
            return False
    
    # Sprawdź yt-dlp
    print("\n📥 Sprawdzanie yt-dlp...")
    success, output, error = run_command("venv/bin/pip show yt-dlp")
    if success:
        print("✅ yt-dlp zainstalowany")
    else:
        print("📦 Instalowanie yt-dlp...")
        success, output, error = run_command("venv/bin/pip install yt-dlp")
        if success:
            print("✅ yt-dlp zainstalowany")
        else:
            print(f"⚠️  Błąd instalacji yt-dlp: {error}")
    
    # Utwórz foldery
    print("\n📁 Tworzenie folderów...")
    os.makedirs('uploads', exist_ok=True)
    os.makedirs('temp', exist_ok=True)
    print("✅ Foldery utworzone")
    
    print("\n✅ Setup zakończony pomyślnie!")
    print("\n🚀 Aby uruchomić aplikację:")
    print("   source venv/bin/activate")
    print("   python app.py")
    print("\n🌐 Aplikacja będzie dostępna pod adresem: http://localhost:5000")
    
    return True

if __name__ == "__main__":
    main()