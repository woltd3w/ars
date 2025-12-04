#!/usr/bin/env python3
"""
TEST AUDIO RECOGNITION TOOL
Ten skrypt testuje podstawowe funkcjonalności aplikacji Audio Recognition Tool.
"""

import requests
import json
import time

def test_api_health():
    """Testuje endpoint health check"""
    print("🧪 Test 1: Health Check API")
    try:
        response = requests.get("http://localhost:5000/api/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Status: {data['status']}")
            print(f"✅ Message: {data['message']}")
            return True
        else:
            print(f"❌ Błąd: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Błąd połączenia: {e}")
        return False

def test_requirements():
    """Testuje czy wszystkie wymagane biblioteki są dostępne"""
    print("\n🧪 Test 2: Sprawdzenie bibliotek")
    
    required_modules = [
        'flask', 'requests', 'librosa', 'numpy', 
        'yt_dlp', 'scipy', 'soundfile', 'aubio', 'werkzeug'
    ]
    
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module} - BRAK")
            missing_modules.append(module)
    
    if missing_modules:
        print(f"\n⚠️  Brakujące moduły: {', '.join(missing_modules)}")
        print("Uruchom: uv add " + " ".join(missing_modules))
        return False
    else:
        print("✅ Wszystkie biblioteki są dostępne")
        return True

def test_file_upload_functionality():
    """Symuluje test uploadu pliku"""
    print("\n🧪 Test 3: Funkcjonalność uploadu")
    print("📝 UWAGA: Ten test wymaga interakcji przez przeglądarkę")
    print("🌐 Otwórz: http://localhost:5000")
    print("🔧 Testowe funkcjonalności:")
    print("   - Upload pliku MP3/WAV (drag & drop)")
    print("   - Input URL YouTube")
    print("   - Analiza i wyświetlenie wyników")
    
    return True

def main():
    print("🎵 AUDIO RECOGNITION TOOL - TEST")
    print("=" * 50)
    
    # Test 1: Health Check
    health_ok = test_api_health()
    
    # Test 2: Biblioteki
    libs_ok = test_requirements()
    
    # Test 3: Upload (informacyjny)
    upload_info = test_file_upload_functionality()
    
    print("\n" + "=" * 50)
    print("📊 PODSUMOWANIE TESTÓW:")
    print(f"API Health Check: {'✅ OK' if health_ok else '❌ BŁĄD'}")
    print(f"Biblioteki: {'✅ OK' if libs_ok else '❌ BRAK'}")
    print(f"Upload Test: ℹ️  WYMAGA PRZEGLĄDARKI")
    
    if health_ok and libs_ok:
        print("\n🎉 APLIKACJA JEST GOTOWA DO UŻYCIA!")
        print("🌐 Otwórz: http://localhost:5000")
    else:
        print("\n⚠️  NAPRAW PROBLEMY PRZED UŻYCIEM")
    
    print("\n📚 Dokumentacja:")
    print("   - README.md - Kompletne instrukcje")
    print("   - DEPLOYMENT.md - Instrukcje wdrożenia")
    
    return health_ok and libs_ok

if __name__ == "__main__":
    main()