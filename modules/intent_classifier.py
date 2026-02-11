"""Intent classification module using Groq API."""
import json
from groq import Groq
from typing import Optional
from pydantic import ValidationError
from modules.models import Intent
from config.settings import GROQ_API_KEY, GROQ_MODEL, INTENT_SYSTEM_PROMPT
import logging

logger = logging.getLogger(__name__)


class IntentClassifier:
    """Classifies user intent using Groq API with advanced action detection."""
    
    def __init__(self):
        if not GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY not set in environment")
        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = GROQ_MODEL
        
    def classify(self, user_text: str) -> Optional[Intent]:
        """
        Classify user intent from transcribed text.
        
        Args:
            user_text: Transcribed speech text
            
        Returns:
            Intent object or None if classification failed
        """
        try:
            # Call Groq API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": INTENT_SYSTEM_PROMPT},
                    {"role": "user", "content": user_text}
                ],
                temperature=0.1,
                max_tokens=200,
                response_format={"type": "json_object"}
            )
            
            response_text = response.choices[0].message.content.strip()
            
            # Parse JSON response
            intent_data = json.loads(response_text)
            
            # Validate against schema
            intent = Intent(**intent_data)
            
            print(f"🧠 Intent: {intent.intent}")
            print(f"   Target: {intent.target}")
            if intent.action:
                print(f"   Action: {intent.action}")
            if intent.parameters:
                print(f"   Parameters: {intent.parameters}")
            print(f"   Confidence: {intent.confidence}")
            
            logger.info(f"Classified intent: {intent.dict()}")
            return intent
            
        except json.JSONDecodeError as e:
            print(f"❌ Invalid JSON from AI: {e}")
            if 'response_text' in locals():
                print(f"Response: {response_text}")
            logger.error(f"JSON decode error: {e}")
            return None
        except ValidationError as e:
            print(f"❌ Intent schema validation failed: {e}")
            logger.error(f"Validation error: {e}")
            return None
        except Exception as e:
            print(f"❌ Intent classification error: {e}")
            logger.error(f"Classification error: {e}")
            return None
