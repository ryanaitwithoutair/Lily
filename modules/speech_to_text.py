"""Speech to text conversion module."""
import speech_recognition as sr
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class SpeechToText:
    """Converts audio files to text using Google Speech Recognition."""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        # Adjust recognizer sensitivity
        self.recognizer.energy_threshold = 4000
        self.recognizer.dynamic_energy_threshold = True
        
    def convert(self, audio_file_path: str) -> Optional[str]:
        """
        Convert audio file to text.
        
        Args:
            audio_file_path: Path to WAV audio file
            
        Returns:
            Transcribed text or None if failed
        """
        try:
            with sr.AudioFile(audio_file_path) as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.record(source)
                
            # Recognize speech using Google Speech Recognition
            text = self.recognizer.recognize_google(audio)
            print(f"📝 Transcribed: '{text}'")
            logger.info(f"Transcribed: {text}")
            return text
            
        except sr.UnknownValueError:
            print("❌ Could not understand audio")
            logger.warning("Speech not recognized")
            return None
        except sr.RequestError as e:
            print(f"❌ Speech recognition service error: {e}")
            logger.error(f"Speech recognition error: {e}")
            return None
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            logger.error(f"Unexpected error in speech recognition: {e}")
            return None
