"""Modules package initialization."""
from .models import Intent
from .voice_capture import VoiceCapture
from .speech_to_text import SpeechToText
from .intent_classifier import IntentClassifier
from .local_intent_classifier import LocalIntentClassifier
from .validator import IntentValidator
from .executor import CommandExecutor
from .browser_automation import BrowserAutomation
from .desktop_automation import DesktopAutomation

__all__ = [
    'Intent',
    'VoiceCapture',
    'SpeechToText',
    'IntentClassifier',
    'LocalIntentClassifier',
    'IntentValidator',
    'CommandExecutor',
    'BrowserAutomation',
    'DesktopAutomation',
]
