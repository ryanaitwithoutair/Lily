"""Desktop automation module using pyautogui."""
import pyautogui
import time
import logging
from typing import Optional

logger = logging.getLogger(__name__)

# Safety settings
pyautogui.FAILSAFE = True  # Move mouse to corner to abort
pyautogui.PAUSE = 0.5  # Pause between actions


class DesktopAutomation:
    """Handles desktop-level automation (keyboard, mouse, system)."""
    
    def __init__(self):
        self.screen_width, self.screen_height = pyautogui.size()
        logger.info(f"Screen size: {self.screen_width}x{self.screen_height}")
    
    def type_text(self, text: str, interval: float = 0.1) -> bool:
        """
        Type text using keyboard.
        
        Args:
            text: Text to type
            interval: Delay between keystrokes
            
        Returns:
            True if successful
        """
        try:
            pyautogui.write(text, interval=interval)
            logger.info(f"Typed text: {text[:50]}...")
            return True
        except Exception as e:
            logger.error(f"Typing error: {e}")
            return False
    
    def press_key(self, key: str, times: int = 1) -> bool:
        """
        Press a keyboard key.
        
        Args:
            key: Key name (e.g., 'enter', 'tab', 'volumeup')
            times: Number of times to press
            
        Returns:
            True if successful
        """
        try:
            for _ in range(times):
                pyautogui.press(key)
            logger.info(f"Pressed key: {key} ({times} times)")
            return True
        except Exception as e:
            logger.error(f"Key press error: {e}")
            return False
    
    def hotkey(self, *keys) -> bool:
        """
        Press hotkey combination.
        
        Args:
            *keys: Keys to press together (e.g., 'ctrl', 'c')
            
        Returns:
            True if successful
        """
        try:
            pyautogui.hotkey(*keys)
            logger.info(f"Pressed hotkey: {'+'.join(keys)}")
            return True
        except Exception as e:
            logger.error(f"Hotkey error: {e}")
            return False
    
    def volume_up(self, steps: int = 2) -> bool:
        """Increase system volume."""
        return self.press_key('volumeup', steps)
    
    def volume_down(self, steps: int = 2) -> bool:
        """Decrease system volume."""
        return self.press_key('volumedown', steps)
    
    def volume_mute(self) -> bool:
        """Mute/unmute system volume."""
        return self.press_key('volumemute')
    
    def screenshot(self, filename: str = "screenshot.png") -> bool:
        """
        Take a screenshot.
        
        Args:
            filename: Output filename
            
        Returns:
            True if successful
        """
        try:
            screenshot = pyautogui.screenshot()
            screenshot.save(filename)
            print(f"✓ Screenshot saved: {filename}")
            logger.info(f"Screenshot saved: {filename}")
            return True
        except Exception as e:
            logger.error(f"Screenshot error: {e}")
            return False
    
    def click(self, x: int, y: int, clicks: int = 1, button: str = 'left') -> bool:
        """
        Click at specific coordinates.
        
        Args:
            x: X coordinate
            y: Y coordinate
            clicks: Number of clicks
            button: Mouse button ('left', 'right', 'middle')
            
        Returns:
            True if successful
        """
        try:
            pyautogui.click(x, y, clicks=clicks, button=button)
            logger.info(f"Clicked at ({x}, {y})")
            return True
        except Exception as e:
            logger.error(f"Click error: {e}")
            return False
    
    def move_mouse(self, x: int, y: int, duration: float = 0.5) -> bool:
        """
        Move mouse to coordinates.
        
        Args:
            x: X coordinate
            y: Y coordinate
            duration: Movement duration
            
        Returns:
            True if successful
        """
        try:
            pyautogui.moveTo(x, y, duration=duration)
            logger.info(f"Moved mouse to ({x}, {y})")
            return True
        except Exception as e:
            logger.error(f"Mouse move error: {e}")
            return False
