"""Command execution layer with browser and desktop automation."""
import subprocess
import webbrowser
import logging
from typing import Optional
from fuzzywuzzy import fuzz

from modules.models import Intent
from modules.browser_automation import BrowserAutomation
from modules.desktop_automation import DesktopAutomation
from config.settings import (
    APP_MAPPINGS,
    WEBSITE_ACTIONS,
    ENABLE_BROWSER_AUTOMATION,
    ENABLE_DESKTOP_AUTOMATION
)

logger = logging.getLogger(__name__)


class CommandExecutor:
    """Executes validated intents with advanced automation capabilities."""
    
    def __init__(self):
        self.app_mappings = APP_MAPPINGS
        self.website_actions = WEBSITE_ACTIONS
        
        # Initialize automation modules
        self.browser = BrowserAutomation() if ENABLE_BROWSER_AUTOMATION else None
        self.desktop = DesktopAutomation() if ENABLE_DESKTOP_AUTOMATION else None
        
        logger.info("CommandExecutor initialized")
        
    def execute(self, intent: Intent) -> bool:
        """
        Execute the validated intent.
        
        Args:
            intent: Validated intent object
            
        Returns:
            True to continue running, False to exit
        """
        try:
            if intent.intent == "exit":
                return self._handle_exit()
            
            elif intent.intent == "open_app":
                return self._open_app(intent.target)
            
            elif intent.intent == "open_website":
                return self._open_website(intent.target)
            
            elif intent.intent == "browser_action":
                return self._browser_action(intent)
            
            elif intent.intent == "search":
                return self._search(intent)
            
            elif intent.intent == "play_video":
                return self._play_video(intent)
            
            elif intent.intent == "send_email":
                return self._send_email(intent)
            
            elif intent.intent == "system_control":
                return self._system_control(intent)
            
            elif intent.intent == "unknown":
                print("💬 I didn't understand that command")
                return True
            
            else:
                print(f"❌ No handler for intent: {intent.intent}")
                logger.warning(f"Unhandled intent: {intent.intent}")
                return False
                
        except Exception as e:
            print(f"❌ Execution error: {e}")
            logger.error(f"Execution error: {e}")
            return True  # Continue running despite error
    
    def _handle_exit(self) -> bool:
        """Handle exit intent."""
        print("👋 Goodbye!")
        if self.browser:
            self.browser.close()
        logger.info("Assistant exiting")
        return False  # Signal to stop main loop
    
    def _open_app(self, target: str) -> bool:
        """
        Open a Windows application.
        
        Args:
            target: Application name
            
        Returns:
            True if successful
        """
        target_lower = target.lower().strip()
        
        # Direct mapping lookup
        if target_lower in self.app_mappings:
            executable = self.app_mappings[target_lower]
            return self._launch_executable(executable)
        
        # Fuzzy match attempt
        best_match = None
        best_score = 0
        
        for app_name, executable in self.app_mappings.items():
            score = fuzz.ratio(target_lower, app_name)
            if score > best_score and score > 70:  # 70% similarity threshold
                best_score = score
                best_match = executable
        
        if best_match:
            return self._launch_executable(best_match)
        
        # Fallback: try direct execution
        print(f"⚠️  App '{target}' not in mappings, attempting direct launch...")
        return self._launch_executable(f"{target}.exe")
    
    def _launch_executable(self, executable: str) -> bool:
        """
        Launch a Windows executable.
        
        Args:
            executable: Name of executable file
            
        Returns:
            True if successful
        """
        try:
            # Use subprocess without shell=True for better security
            subprocess.Popen(executable)
            print(f"✓ Launched: {executable}")
            logger.info(f"Launched: {executable}")
            return True
        except Exception as e:
            print(f"❌ Failed to launch {executable}: {e}")
            logger.error(f"Launch failed: {executable} - {e}")
            return False
    
    def _open_website(self, target: str) -> bool:
        """
        Open a website in browser.
        
        Args:
            target: Website name or URL
            
        Returns:
            True if successful
        """
        target_lower = target.lower().strip()
        
        # Get URL from mappings
        if target_lower in self.website_actions:
            url = self.website_actions[target_lower]["url"]
        elif target_lower.startswith("http"):
            url = target_lower
        else:
            # Assume it's a domain
            url = f"https://{target_lower}"
            if not target_lower.endswith((".com", ".org", ".net", ".io")):
                url += ".com"
        
        # Use browser automation if available, otherwise default browser
        if ENABLE_BROWSER_AUTOMATION and self.browser:
            return self.browser.open_website(url)
        else:
            return self._open_url(url)
    
    def _open_url(self, url: str) -> bool:
        """
        Open URL in default browser.
        
        Args:
            url: Full URL to open
            
        Returns:
            True if successful
        """
        try:
            webbrowser.open(url)
            print(f"✓ Opened: {url}")
            logger.info(f"Opened URL: {url}")
            return True
        except Exception as e:
            print(f"❌ Failed to open {url}: {e}")
            logger.error(f"URL open failed: {e}")
            return False
    
    def _browser_action(self, intent: Intent) -> bool:
        """
        Perform browser action with automation.
        
        Args:
            intent: Intent with action and parameters
            
        Returns:
            True if successful
        """
        if not ENABLE_BROWSER_AUTOMATION or not self.browser:
            print("⚠️  Browser automation disabled")
            return self._open_website(intent.target)
        
        target = intent.target
        action = intent.action
        params = intent.parameters
        
        # Handle different actions
        if action == "search":
            query = params.get("query", "")
            if target == "google":
                return self.browser.google_search(query)
            else:
                return self.browser.generic_search(target, query)
        
        elif action == "play":
            query = params.get("query", "")
            if target == "youtube":
                return self.browser.youtube_play_video(query)
        
        # Default: just open the website
        return self._open_website(target)
    
    def _search(self, intent: Intent) -> bool:
        """
        Perform search action.
        
        Args:
            intent: Search intent
            
        Returns:
            True if successful
        """
        if not ENABLE_BROWSER_AUTOMATION or not self.browser:
            # Fallback to opening search URL
            query = intent.parameters.get("query", "")
            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            return self._open_url(url)
        
        query = intent.parameters.get("query", "")
        target = intent.target or "google"
        
        if target == "google":
            return self.browser.google_search(query)
        else:
            return self.browser.generic_search(target, query)
    
    def _play_video(self, intent: Intent) -> bool:
        """
        Play video on YouTube.
        
        Args:
            intent: Play video intent
            
        Returns:
            True if successful
        """
        if not ENABLE_BROWSER_AUTOMATION or not self.browser:
            print("⚠️  Browser automation disabled")
            return self._open_website("youtube")
        
        query = intent.parameters.get("query", "lofi hip hop radio")
        return self.browser.youtube_play_video(query)
    
    def _send_email(self, intent: Intent) -> bool:
        """
        Compose email in Gmail.
        
        Args:
            intent: Email intent
            
        Returns:
            True if successful
        """
        if not ENABLE_BROWSER_AUTOMATION or not self.browser:
            print("⚠️  Browser automation disabled")
            return self._open_website("gmail")
        
        recipient = intent.parameters.get("to", "")
        subject = intent.parameters.get("subject", "")
        body = intent.parameters.get("body", "")
        
        return self.browser.gmail_compose(recipient, subject, body)
    
    def _system_control(self, intent: Intent) -> bool:
        """
        Control system settings.
        
        Args:
            intent: System control intent
            
        Returns:
            True if successful
        """
        if not ENABLE_DESKTOP_AUTOMATION or not self.desktop:
            print("⚠️  Desktop automation disabled")
            return True
        
        target = intent.target
        action = intent.action
        
        if target == "volume":
            if action == "increase" or action == "up":
                return self.desktop.volume_up()
            elif action == "decrease" or action == "down":
                return self.desktop.volume_down()
            elif action == "mute":
                return self.desktop.volume_mute()
        
        elif target == "screenshot":
            return self.desktop.screenshot()
        
        print(f"⚠️  Unknown system control: {target} {action}")
        return True
    
    def cleanup(self):
        """Cleanup resources."""
        if self.browser:
            self.browser.close()
        logger.info("CommandExecutor cleanup complete")
