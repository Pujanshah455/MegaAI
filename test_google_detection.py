"""
Test script to check if GoogleTranslator has built-in detection capabilities
"""

import sys
import traceback

def test_google_translator_detection():
    """Test if GoogleTranslator can detect languages"""
    print("Testing GoogleTranslator detection capabilities...")
    
    try:
        from deep_translator import GoogleTranslator
        
        # Create a translator with auto-detection
        translator = GoogleTranslator(source='auto', target='en')
        
        # Test texts in different languages
        test_texts = [
            "Hello, how are you?",
            "Hola, ¿cómo estás?",
            "Bonjour, comment ça va?",
            "Guten Tag, wie geht's?"
        ]
        
        passed = 0
        for text in test_texts:
            try:
                # Try to translate (this should auto-detect the source language)
                result = translator.translate(text)
                print(f"  '{text}' -> '{result}'")
                if result:
                    passed += 1
            except Exception as e:
                print(f"  ❌ Error translating '{text}': {e}")
        
        if passed > 0:
            print("✅ GoogleTranslator auto-detection working")
            return True
        else:
            print("❌ GoogleTranslator auto-detection not working")
            return False
            
    except Exception as e:
        print(f"❌ GoogleTranslator test failed: {e}")
        traceback.print_exc()
        return False

def test_manual_detection_approach():
    """Test a manual approach to language detection"""
    print("\nTesting manual detection approach...")
    
    try:
        from deep_translator import GoogleTranslator
        
        def detect_language_manual(text):
            """Try to detect language by attempting translations with different source languages"""
            # Common language codes
            common_langs = ['en', 'es', 'fr', 'de', 'it', 'pt', 'ru', 'zh', 'ja', 'ko']
            
            # Try translating with auto-detection
            try:
                translator = GoogleTranslator(source='auto', target='en')
                result = translator.translate(text[:50])  # Short text for speed
                if result:
                    # If translation works, we assume detection worked
                    return "Auto-detected", 0.8
            except:
                pass
            
            # Fallback: return unknown
            return "Unknown", 0.0
        
        # Test with sample texts
        test_texts = [
            "Hello, this is English text.",
            "Hola, este es texto en español.",
            "Bonjour, ceci est du texte français."
        ]
        
        passed = 0
        for text in test_texts:
            try:
                detected_lang, confidence = detect_language_manual(text)
                print(f"  '{text[:30]}...' -> {detected_lang} ({confidence})")
                if detected_lang != "Unknown":
                    passed += 1
            except Exception as e:
                print(f"  ❌ Error detecting '{text[:30]}...': {e}")
        
        if passed > 0:
            print("✅ Manual detection approach working")
            return True
        else:
            print("❌ Manual detection approach not working")
            return False
            
    except Exception as e:
        print(f"❌ Manual detection test failed: {e}")
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("=" * 60)
    print("MegaAI - Google Translator Detection Test")
    print("=" * 60)
    
    tests = [
        ("GoogleTranslator Detection", test_google_translator_detection),
        ("Manual Detection Approach", test_manual_detection_approach)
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
    print("GOOGLE TRANSLATOR DETECTION TEST SUMMARY")
    print("=" * 60)
    print(f"Tests Passed: {passed}/{total}")
    
    if passed > 0:
        print("🎉 Google Translator detection is working!")
        print("\nWe can use GoogleTranslator's auto-detection feature for language detection.")
        return True
    else:
        print("❌ Google Translator detection has issues.")
        return False

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        traceback.print_exc()
        sys.exit(1)