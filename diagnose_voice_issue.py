"""
Diagnostic script for voice translation issues
"""

import sys
import traceback

def test_microphone_access():
    """Test if we can access the microphone"""
    print("Testing microphone access...")
    
    try:
        import speech_recognition as sr
        
        # Test recognizer initialization
        recognizer = sr.Recognizer()
        print("✅ Speech recognizer initialized successfully")
        
        # Test microphone access
        try:
            with sr.Microphone() as source:
                print("✅ Microphone accessed successfully")
                print(f"  - Microphone sample rate: {source.SAMPLE_RATE}")
                print(f"  - Microphone chunk size: {source.CHUNK}")
                return True
        except Exception as e:
            print(f"❌ Microphone access failed: {e}")
            print("Possible causes:")
            print("  - No microphone connected")
            print("  - Microphone permissions not granted")
            print("  - Audio driver issues")
            return False
            
    except Exception as e:
        print(f"❌ Speech recognition test failed: {e}")
        traceback.print_exc()
        return False

def test_speech_recognition():
    """Test basic speech recognition functionality"""
    print("\nTesting speech recognition...")
    
    try:
        import speech_recognition as sr
        
        # This is just a basic test of the library
        recognizer = sr.Recognizer()
        print("✅ Speech recognition library working")
        return True
    except Exception as e:
        print(f"❌ Speech recognition library test failed: {e}")
        traceback.print_exc()
        return False

def test_text_to_speech():
    """Test text-to-speech functionality"""
    print("\nTesting text-to-speech...")
    
    try:
        import pyttsx3
        
        # Test TTS engine initialization
        engine = pyttsx3.init()
        print("✅ TTS engine initialized successfully")
        
        # Test getting voices
        voices = engine.getProperty('voices')
        print(f"✅ Found {len(voices)} available voices")
        if voices:
            print(f"  - Primary voice: {voices[0].name}")
        
        # Test setting properties
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 0.9)
        print("✅ TTS properties set successfully")
        
        return True
    except Exception as e:
        print(f"❌ Text-to-speech test failed: {e}")
        traceback.print_exc()
        return False

def test_py_audio():
    """Test PyAudio installation"""
    print("\nTesting PyAudio...")
    
    try:
        import pyaudio
        print("✅ PyAudio imported successfully")
        
        # Test PyAudio initialization
        pa = pyaudio.PyAudio()
        print(f"✅ PyAudio initialized successfully")
        print(f"  - Audio devices: {pa.get_device_count()}")
        pa.terminate()
        return True
    except Exception as e:
        print(f"❌ PyAudio test failed: {e}")
        traceback.print_exc()
        return False

def main():
    """Main diagnostic function"""
    print("=" * 60)
    print("MegaAI - Voice Translation Diagnostic Tool")
    print("=" * 60)
    
    tests = [
        ("Microphone Access", test_microphone_access),
        ("Speech Recognition", test_speech_recognition),
        ("Text-to-Speech", test_text_to_speech),
        ("PyAudio", test_py_audio)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{'-' * 40}")
        print(f"Running: {test_name}")
        print('-' * 40)
        
        if test_func():
            passed += 1
            print(f"✅ {test_name} PASSED")
        else:
            print(f"❌ {test_name} FAILED")
    
    # Summary
    print("\n" + "=" * 60)
    print("DIAGNOSTIC SUMMARY")
    print("=" * 60)
    print(f"Tests Passed: {passed}/{total}")
    
    if passed == total:
        print("🎉 All tests passed! Voice translation should work correctly.")
        print("\nIf you're still experiencing issues:")
        print("1. Check your internet connection (required for speech recognition)")
        print("2. Ensure your browser allows microphone access")
        print("3. Try speaking clearly in a quiet environment")
        print("4. Check if your microphone is properly connected")
        return True
    else:
        print("❌ Some tests failed. Voice translation may not work properly.")
        print("\nCommon solutions:")
        print("1. Check microphone connection and permissions")
        print("2. Reinstall audio libraries: pip install pyaudio speechrecognition pyttsx3")
        print("3. Update your audio drivers")
        print("4. Ensure internet connectivity for speech recognition")
        return False

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        traceback.print_exc()
        sys.exit(1)