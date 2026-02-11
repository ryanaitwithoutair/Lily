"""Utility functions for the voice assistant."""
import os
import json
import logging
from datetime import datetime
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class CommandHistory:
    """Track and manage command history."""
    
    def __init__(self, history_file: str = "command_history.json"):
        self.history_file = history_file
        self.commands = self._load_history()
    
    def _load_history(self) -> List[Dict[str, Any]]:
        """Load command history from file."""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def add_command(self, user_text: str, intent: Dict[str, Any], success: bool):
        """Add command to history."""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "user_text": user_text,
            "intent": intent,
            "success": success
        }
        self.commands.append(entry)
        self._save_history()
    
    def _save_history(self):
        """Save command history to file."""
        try:
            with open(self.history_file, 'w') as f:
                json.dump(self.commands[-100:], f, indent=2)  # Keep last 100
        except Exception as e:
            logger.error(f"Failed to save history: {e}")
    
    def get_recent(self, count: int = 10) -> List[Dict[str, Any]]:
        """Get recent commands."""
        return self.commands[-count:]
    
    def get_stats(self) -> Dict[str, Any]:
        """Get usage statistics."""
        if not self.commands:
            return {"total": 0}
        
        total = len(self.commands)
        successful = sum(1 for cmd in self.commands if cmd.get("success"))
        
        # Count intent types
        intent_counts = {}
        for cmd in self.commands:
            intent_type = cmd.get("intent", {}).get("intent", "unknown")
            intent_counts[intent_type] = intent_counts.get(intent_type, 0) + 1
        
        return {
            "total": total,
            "successful": successful,
            "success_rate": f"{(successful/total*100):.1f}%",
            "intent_breakdown": intent_counts
        }


def sanitize_filename(filename: str) -> str:
    """Remove invalid characters from filename."""
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    return filename


def format_duration(seconds: float) -> str:
    """Format duration in human-readable format."""
    if seconds < 60:
        return f"{seconds:.1f}s"
    elif seconds < 3600:
        minutes = seconds / 60
        return f"{minutes:.1f}m"
    else:
        hours = seconds / 3600
        return f"{hours:.1f}h"


def check_dependencies():
    """Check if all required dependencies are installed."""
    required = [
        'sounddevice',
        'numpy',
        'scipy',
        'speech_recognition',
        'groq',
        'pydantic',
        'selenium',
        'pyautogui',
        'fuzzywuzzy'
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    if missing:
        print("❌ Missing dependencies:")
        for pkg in missing:
            print(f"   - {pkg}")
        print("\nInstall with: pip install -r requirements.txt")
        return False
    
    print("✓ All dependencies installed")
    return True


def get_system_info() -> Dict[str, str]:
    """Get system information."""
    import platform
    import sys
    
    return {
        "os": platform.system(),
        "os_version": platform.version(),
        "python_version": sys.version.split()[0],
        "architecture": platform.machine()
    }
