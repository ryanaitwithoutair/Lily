"""Voice capture module using sounddevice."""
import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
from config.settings import SAMPLE_RATE, CHANNELS, RECORDING_DURATION, AUDIO_FILE_PATH
import logging

logger = logging.getLogger(__name__)


class VoiceCapture:
    """Handles audio recording from microphone."""
    
    def __init__(self):
        self.sample_rate = SAMPLE_RATE
        self.channels = CHANNELS
        self.duration = RECORDING_DURATION
        
    def record(self) -> str:
        """
        Record audio from microphone and save to WAV file.
        
        Returns:
            str: Path to saved audio file
            
        Raises:
            RuntimeError: If microphone access fails
        """
        try:
            print(f"🎤 Listening for {self.duration} seconds...")
            
            # Record audio
            audio_data = sd.rec(
                int(self.duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=self.channels,
                dtype=np.int16
            )
            sd.wait()  # Wait for recording to complete
            
            # Save to WAV file
            write(AUDIO_FILE_PATH, self.sample_rate, audio_data)
            print("✓ Recording complete")
            
            logger.info("Audio recorded successfully")
            return AUDIO_FILE_PATH
            
        except Exception as e:
            logger.error(f"Microphone error: {e}")
            print(f"❌ Microphone error: {e}")
            print("   Please check your microphone connection")
            raise RuntimeError(f"Failed to record audio: {e}")
