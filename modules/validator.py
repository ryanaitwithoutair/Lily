"""Intent validation and security layer."""
from typing import Optional
from modules.models import Intent
from config.settings import ALLOWED_INTENTS, MIN_CONFIDENCE
import logging

logger = logging.getLogger(__name__)


class IntentValidator:
    """Validates intents against security rules."""
    
    CONFIDENCE_LEVELS = {"low": 0, "medium": 1, "high": 2}
    
    def __init__(self):
        self.allowed_intents = ALLOWED_INTENTS
        self.min_confidence = MIN_CONFIDENCE
        
    def validate(self, intent: Intent) -> Optional[Intent]:
        """
        Validate intent against security rules.
        
        Args:
            intent: Classified intent object
            
        Returns:
            Intent if valid, None otherwise
        """
        # Check intent is in allowed list
        if intent.intent not in self.allowed_intents:
            print(f"⚠️  Rejected: Intent '{intent.intent}' not in allow-list")
            logger.warning(f"Rejected intent: {intent.intent}")
            return None
        
        # Check confidence level
        if self.CONFIDENCE_LEVELS[intent.confidence] < self.CONFIDENCE_LEVELS[self.min_confidence]:
            print(f"⚠️  Rejected: Confidence '{intent.confidence}' below minimum '{self.min_confidence}'")
            logger.warning(f"Rejected low confidence: {intent.confidence}")
            return None
        
        # Unknown intents are valid but won't execute
        if intent.intent == "unknown":
            print("ℹ️  Unknown intent - no action will be taken")
            return intent
        
        # Validate target is present for action intents
        if intent.intent in ["open_app", "open_website", "browser_action", "play_video", "search"] and not intent.target:
            print("⚠️  Rejected: Action intent requires target")
            logger.warning("Rejected: missing target")
            return None
        
        print("✓ Intent validated")
        logger.info("Intent validated successfully")
        return intent
