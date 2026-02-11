"""Configuration settings for the advanced voice assistant."""
import os
from typing import Dict, List, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.3-70b-versatile"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# Audio Settings
SAMPLE_RATE = int(os.getenv("SAMPLE_RATE", 16000))
CHANNELS = 1
RECORDING_DURATION = int(os.getenv("RECORDING_DURATION", 5))
AUDIO_FILE_PATH = "temp_audio.wav"

# Security Settings
ENABLE_BROWSER_AUTOMATION = os.getenv("ENABLE_BROWSER_AUTOMATION", "true").lower() == "true"
ENABLE_DESKTOP_AUTOMATION = os.getenv("ENABLE_DESKTOP_AUTOMATION", "true").lower() == "true"
ENABLE_FILE_OPERATIONS = os.getenv("ENABLE_FILE_OPERATIONS", "false").lower() == "true"

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = os.getenv("LOG_FILE", "assistant.log")

# Intent Configuration
ALLOWED_INTENTS = [
    "open_app",
    "open_website", 
    "browser_action",
    "search",
    "play_video",
    "send_email",
    "system_control",
    "exit",
    "unknown"
]

MIN_CONFIDENCE = "medium"

# Application Mappings
APP_MAPPINGS: Dict[str, str] = {
    # Browsers
    "chrome": "chrome.exe",
    "google chrome": "chrome.exe",
    "browser": "chrome.exe",
    "firefox": "firefox.exe",
    "edge": "msedge.exe",
    
    # Productivity
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "calc": "calc.exe",
    "paint": "mspaint.exe",
    "explorer": "explorer.exe",
    "file explorer": "explorer.exe",
    
    # Development
    "vscode": "code.exe",
    "visual studio code": "code.exe",
    "code": "code.exe",
    "pycharm": "pycharm64.exe",
    "intellij": "idea64.exe",
    
    # Microsoft Office
    "word": "winword.exe",
    "excel": "excel.exe",
    "powerpoint": "powerpnt.exe",
    "outlook": "outlook.exe",
    
    # Communication
    "teams": "teams.exe",
    "zoom": "zoom.exe",
    "discord": "discord.exe",
    "slack": "slack.exe",
    "skype": "skype.exe",
    
    # Media
    "spotify": "spotify.exe",
    "vlc": "vlc.exe",
    "media player": "wmplayer.exe",
    
    # System
    "task manager": "taskmgr.exe",
    "control panel": "control.exe",
    "settings": "ms-settings:",
}

# Website Mappings with Actions
WEBSITE_ACTIONS: Dict[str, Dict[str, Any]] = {
    "youtube": {
        "url": "https://www.youtube.com",
        "actions": {
            "play_lofi": {
                "search_query": "lofi hip hop radio",
                "click_first": True
            },
            "play_music": {
                "search_query": "{query}",
                "click_first": True
            },
            "search": {
                "search_query": "{query}",
                "click_first": False
            }
        }
    },
    "gmail": {
        "url": "https://mail.google.com",
        "actions": {
            "compose": {
                "button_xpath": "//div[@role='button' and contains(., 'Compose')]",
                "fields": ["to", "subject", "body"]
            },
            "search": {
                "search_box": "//input[@name='q']",
                "query": "{query}"
            }
        }
    },
    "google": {
        "url": "https://www.google.com",
        "actions": {
            "search": {
                "search_box": "//textarea[@name='q']",
                "query": "{query}"
            }
        }
    },
    "github": {
        "url": "https://github.com",
        "actions": {
            "search": {
                "search_box": "//input[@placeholder='Search or jump to...']",
                "query": "{query}"
            },
            "my_repos": {
                "url_append": "/username?tab=repositories"
            }
        }
    },
    "stackoverflow": {
        "url": "https://stackoverflow.com",
        "actions": {
            "search": {
                "search_box": "//input[@name='q']",
                "query": "{query}"
            }
        }
    },
    "reddit": {
        "url": "https://www.reddit.com",
        "actions": {
            "search": {
                "search_box": "//input[@placeholder='Search Reddit']",
                "query": "{query}"
            }
        }
    },
    "twitter": {
        "url": "https://twitter.com",
        "actions": {}
    },
    "facebook": {
        "url": "https://www.facebook.com",
        "actions": {}
    },
    "linkedin": {
        "url": "https://www.linkedin.com",
        "actions": {}
    },
    "netflix": {
        "url": "https://www.netflix.com",
        "actions": {
            "search": {
                "search_box": "//input[@placeholder='Search']",
                "query": "{query}"
            }
        }
    },
    "amazon": {
        "url": "https://www.amazon.com",
        "actions": {
            "search": {
                "search_box": "//input[@id='twotabsearchtextbox']",
                "query": "{query}"
            }
        }
    },
}

# System Prompts
INTENT_SYSTEM_PROMPT = """You are an advanced intent classifier for a Windows PC voice assistant with browser automation capabilities.

Your job is to analyze user speech and return a JSON object with detailed intent classification.

ALLOWED INTENTS:
1. open_app: Open a desktop application
2. open_website: Open a website (without additional actions)
3. browser_action: Open website AND perform actions (search, click, type, etc.)
4. search: Search on Google or specific website
5. play_video: Play specific video/music on YouTube
6. send_email: Compose email in Gmail
7. system_control: System commands (volume, brightness, shutdown, etc.)
8. exit: Close the assistant
9. unknown: Intent unclear or unsupported

CRITICAL RULES:
1. Return ONLY valid JSON, no markdown, no explanation
2. Use exact schema: {
     "intent": "...", 
     "target": "...", 
     "action": "...",
     "parameters": {...},
     "confidence": "high|medium|low"
   }
3. For complex commands, use browser_action or play_video intents
4. Extract all relevant parameters (search queries, email recipients, etc.)
5. Be intelligent: "play lofi on youtube" = play_video intent, not just open_website

EXAMPLES:

Input: "open chrome"
Output: {"intent": "open_app", "target": "chrome", "action": "", "parameters": {}, "confidence": "high"}

Input: "go to youtube"
Output: {"intent": "open_website", "target": "youtube", "action": "", "parameters": {}, "confidence": "high"}

Input: "play lofi on youtube"
Output: {"intent": "play_video", "target": "youtube", "action": "play_lofi", "parameters": {"query": "lofi hip hop radio"}, "confidence": "high"}

Input: "search for python tutorials on youtube"
Output: {"intent": "browser_action", "target": "youtube", "action": "search", "parameters": {"query": "python tutorials"}, "confidence": "high"}

Input: "open gmail and compose email to john"
Output: {"intent": "send_email", "target": "gmail", "action": "compose", "parameters": {"to": "john"}, "confidence": "high"}

Input: "google how to bake a cake"
Output: {"intent": "search", "target": "google", "action": "search", "parameters": {"query": "how to bake a cake"}, "confidence": "high"}

Input: "increase volume"
Output: {"intent": "system_control", "target": "volume", "action": "increase", "parameters": {}, "confidence": "high"}

Input: "exit" or "quit"
Output: {"intent": "exit", "target": "", "action": "", "parameters": {}, "confidence": "high"}

Input: "what's the weather"
Output: {"intent": "unknown", "target": "", "action": "", "parameters": {}, "confidence": "high"}

Remember: Be smart about parsing complex commands. Extract ALL relevant information into parameters."""

# Browser Automation Settings
BROWSER_WAIT_TIME = 10  # seconds to wait for elements
BROWSER_IMPLICIT_WAIT = 5
HEADLESS_BROWSER = False  # Set to True for headless mode

# Desktop Automation Settings
TYPING_DELAY = 0.1  # Delay between keystrokes
MOUSE_DURATION = 0.5  # Duration for mouse movements
