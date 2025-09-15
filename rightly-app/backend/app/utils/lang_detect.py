from langdetect import detect, DetectorFactory
from typing import Optional

# Ensure consistent results
DetectorFactory.seed = 0

def detect_language(text: str) -> Optional[str]:
    """
    Detect the language of the input text.
    Returns ISO 639-1 code (e.g., 'en', 'hi') or None if detection fails.
    """
    try:
        lang_code = detect(text)
        # Map to supported languages
        lang_map = {
            'en': 'English',
            'hi': 'Hindi',
            'ta': 'Tamil',
            'te': 'Telugu',
            'kn': 'Kannada',
            'ml': 'Malayalam',
            'bn': 'Bengali',
            'mr': 'Marathi',
            'gu': 'Gujarati',
            'pa': 'Punjabi',
            'or': 'Odia',
            'as': 'Assamese',
            'ur': 'Urdu'
        }
        return lang_map.get(lang_code, 'English')  # Default to English
    except:
        return 'English'  # Fallback