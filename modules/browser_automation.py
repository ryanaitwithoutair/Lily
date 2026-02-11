"""Browser automation module using Selenium."""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from typing import Optional, Dict, Any
import time
import logging

from config.settings import (
    WEBSITE_ACTIONS,
    BROWSER_WAIT_TIME,
    BROWSER_IMPLICIT_WAIT,
    HEADLESS_BROWSER
)

logger = logging.getLogger(__name__)


class BrowserAutomation:
    """Handles browser automation with Selenium."""
    
    def __init__(self):
        self.driver: Optional[webdriver.Chrome] = None
        self.wait_time = BROWSER_WAIT_TIME
        
    def initialize_driver(self):
        """Initialize Chrome WebDriver."""
        if self.driver:
            return
            
        try:
            chrome_options = Options()
            
            # Browser settings
            chrome_options.add_argument('--start-maximized')
            chrome_options.add_argument('--disable-blink-features=AutomationControlled')
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            
            if HEADLESS_BROWSER:
                chrome_options.add_argument('--headless')
            
            # Initialize driver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            self.driver.implicitly_wait(BROWSER_IMPLICIT_WAIT)
            
            logger.info("Browser driver initialized")
            
        except Exception as e:
            logger.error(f"Failed to initialize browser: {e}")
            raise
    
    def open_website(self, url: str) -> bool:
        """
        Open a website.
        
        Args:
            url: Website URL
            
        Returns:
            True if successful
        """
        try:
            self.initialize_driver()
            self.driver.get(url)
            time.sleep(2)  # Wait for page load
            logger.info(f"Opened: {url}")
            return True
        except Exception as e:
            logger.error(f"Failed to open {url}: {e}")
            return False
    
    def youtube_play_video(self, search_query: str) -> bool:
        """
        Search and play video on YouTube.
        
        Args:
            search_query: Video search query
            
        Returns:
            True if successful
        """
        try:
            # Open YouTube
            if not self.open_website("https://www.youtube.com"):
                return False
            
            # Wait for search box
            wait = WebDriverWait(self.driver, self.wait_time)
            search_box = wait.until(
                EC.presence_of_element_located((By.NAME, "search_query"))
            )
            
            # Enter search query
            search_box.clear()
            search_box.send_keys(search_query)
            search_box.send_keys(Keys.RETURN)
            
            time.sleep(2)
            
            # Click first video
            first_video = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "a#video-title"))
            )
            first_video.click()
            
            print(f"✓ Playing: {search_query}")
            logger.info(f"Playing YouTube video: {search_query}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to play video: {e}")
            logger.error(f"YouTube play error: {e}")
            return False
    
    def google_search(self, query: str) -> bool:
        """
        Perform Google search.
        
        Args:
            query: Search query
            
        Returns:
            True if successful
        """
        try:
            if not self.open_website("https://www.google.com"):
                return False
            
            wait = WebDriverWait(self.driver, self.wait_time)
            
            # Find search box (multiple possible selectors)
            search_box = None
            selectors = [
                (By.NAME, "q"),
                (By.CSS_SELECTOR, "textarea[name='q']"),
                (By.CSS_SELECTOR, "input[name='q']")
            ]
            
            for by, selector in selectors:
                try:
                    search_box = wait.until(
                        EC.presence_of_element_located((by, selector))
                    )
                    break
                except:
                    continue
            
            if not search_box:
                raise Exception("Could not find search box")
            
            search_box.clear()
            search_box.send_keys(query)
            search_box.send_keys(Keys.RETURN)
            
            print(f"✓ Searched Google for: {query}")
            logger.info(f"Google search: {query}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to search: {e}")
            logger.error(f"Google search error: {e}")
            return False
    
    def gmail_compose(self, recipient: str = "", subject: str = "", body: str = "") -> bool:
        """
        Open Gmail compose window.
        
        Args:
            recipient: Email recipient
            subject: Email subject
            body: Email body
            
        Returns:
            True if successful
        """
        try:
            if not self.open_website("https://mail.google.com"):
                return False
            
            wait = WebDriverWait(self.driver, self.wait_time)
            
            # Click compose button
            compose_button = wait.until(
                EC.element_to_be_clickable((By.XPATH, "//div[@role='button' and contains(., 'Compose')]"))
            )
            compose_button.click()
            
            time.sleep(1)
            
            # Fill in fields if provided
            if recipient:
                to_field = wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "input[aria-label*='To']"))
                )
                to_field.send_keys(recipient)
            
            if subject:
                subject_field = self.driver.find_element(By.CSS_SELECTOR, "input[name='subjectbox']")
                subject_field.send_keys(subject)
            
            if body:
                body_field = self.driver.find_element(By.CSS_SELECTOR, "div[aria-label='Message Body']")
                body_field.send_keys(body)
            
            print("✓ Gmail compose window opened")
            logger.info("Gmail compose opened")
            return True
            
        except Exception as e:
            print(f"❌ Failed to compose email: {e}")
            logger.error(f"Gmail compose error: {e}")
            return False
    
    def generic_search(self, website: str, query: str) -> bool:
        """
        Perform search on a website.
        
        Args:
            website: Website name
            query: Search query
            
        Returns:
            True if successful
        """
        try:
            if website not in WEBSITE_ACTIONS:
                return False
            
            site_config = WEBSITE_ACTIONS[website]
            url = site_config.get("url")
            
            if not url or not self.open_website(url):
                return False
            
            # Get search action config
            search_config = site_config.get("actions", {}).get("search")
            if not search_config:
                return False
            
            wait = WebDriverWait(self.driver, self.wait_time)
            
            # Find search box using xpath or other selector
            search_box_selector = search_config.get("search_box")
            search_box = wait.until(
                EC.presence_of_element_located((By.XPATH, search_box_selector))
            )
            
            search_box.clear()
            search_box.send_keys(query)
            search_box.send_keys(Keys.RETURN)
            
            print(f"✓ Searched {website} for: {query}")
            logger.info(f"{website} search: {query}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to search {website}: {e}")
            logger.error(f"{website} search error: {e}")
            return False
    
    def close(self):
        """Close the browser."""
        if self.driver:
            try:
                self.driver.quit()
                self.driver = None
                logger.info("Browser closed")
            except Exception as e:
                logger.error(f"Error closing browser: {e}")
