"""Local rule-based intent classifier (no API needed)."""
import re
from typing import Optional
from modules.models import Intent
import logging

logger = logging.getLogger(__name__)


class LocalIntentClassifier:
    """Enhanced rule-based intent classifier with action detection."""
    
    def __init__(self):
        self.app_keywords = [
            'chrome', 'browser', 'firefox', 'edge',
            'notepad', 'calculator', 'calc', 'paint',
            'explorer', 'vscode', 'code', 'word', 'excel',
            'powerpoint', 'outlook', 'teams', 'spotify',
            'discord', 'slack', 'zoom', 'vlc'
        ]
        
        self.website_keywords = [
            'youtube', 'google', 'gmail', 'github',
            'stackoverflow', 'reddit', 'twitter', 'facebook',
            'linkedin', 'netflix', 'amazon'
        ]
        
        self.exit_keywords = ['exit', 'quit', 'close', 'stop', 'bye', 'goodbye']
        
        # Action patterns
        self.action_patterns = {
            'play': r'\b(play|watch|listen)\b',
            'search': r'\b(search|find|look for|google)\b',
            'compose': r'\b(compose|write|send|email)\b',
        }
    
    def classify(self, user_text: str) -> Optional[Intent]:
        """
        Classify intent using simple rules with action detection.
        
        Args:
            user_text: Transcribed speech text
            
        Returns:
            Intent object
        """
        text_lower = user_text.lower().strip()
        
        # Check for exit intent
        if any(keyword in text_lower for keyword in self.exit_keywords):
            return Intent(
                intent="exit", 
                target="", 
                action="",
                parameters={},
                confidence="high"
            )
        
        # Detect action type
        detected_action = ""
        for action, pattern in self.action_patterns.items():
            if re.search(pattern, text_lower):
                detected_action = action
                break
        
        # Extract query/parameters
        query = self._extract_query(text_lower)
        
        # Check for YouTube with play action
        if 'youtube' in text_lower and detected_action == 'play':
            return Intent(
                intent="play_video",
                target="youtube",
                action="play_music" if query else "play_lofi",
                parameters={"query": query} if query else {"query": "lofi hip hop radio"},
                confidence="high"
            )
        
        # Check for Gmail compose
        if 'gmail' in text_lower and detected_action == 'compose':
            return Intent(
                intent="send_email",
                target="gmail",
                action="compose",
                parameters={"to": query} if query else {},
                confidence="medium"
            )
        
        # Check for search intent
        if detected_action == 'search' or any(word in text_lower for word in ['google', 'search for']):
            target = 'google'
            for site in self.website_keywords:
                if site in text_lower:
                    target = site
                    break
            
            return Intent(
                intent="search",
                target=target,
                action="search",
                parameters={"query": query} if query else {},
                confidence="high" if query else "medium"
            )
        
        # Remove common command words
        cleaned_text = re.sub(r'\b(open|launch|start|go to|navigate to|show me)\b', '', text_lower).strip()
        
        # Check for website intent
        for keyword in self.website_keywords:
            if keyword in cleaned_text:
                if detected_action and query:
                    return Intent(
                        intent="browser_action",
                        target=keyword,
                        action=detected_action,
                        parameters={"query": query},
                        confidence="high"
                    )
                return Intent(
                    intent="open_website",
                    target=keyword,
                    action="",
                    parameters={},
                    confidence="high"
                )
        
        # Check for app intent
        for keyword in self.app_keywords:
            if keyword in cleaned_text:
                return Intent(
                    intent="open_app",
                    target=keyword,
                    action="",
                    parameters={},
                    confidence="high"
                )
        
        # Unknown intent
        logger.info(f"Could not classify: {user_text}")
        return Intent(
            intent="unknown",
            target="",
            action="",
            parameters={},
            confidence="high"
        )
    
    def _extract_query(self, text: str) -> str:
        """Extract search query or parameters from text."""
        # Remove action words and common prefixes
        patterns = [
            r'(?:play|search for|google|find|look for|watch)\s+(.+?)(?:\s+on\s+\w+)?$',
            r'(?:to|for)\s+(.+)$',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(1).strip()
        
        return ""
