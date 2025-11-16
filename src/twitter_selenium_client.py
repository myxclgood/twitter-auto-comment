"""
Twitter Selenium Client Module
Handles Twitter web automation using Selenium for posting comments with images
"""
import logging
import time
from pathlib import Path
from typing import Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException


class TwitterSeleniumClient:
    """Client for interacting with Twitter using Selenium web automation"""
    
    def __init__(self, config: dict):
        """
        Initialize Twitter Selenium client
        
        Args:
            config: Configuration dictionary
        """
        self.logger = logging.getLogger("TwitterAutoComment.SeleniumClient")
        self.config = config
        self.driver = None
        self.wait_timeout = config.get('wait_timeout', 30)
        
    def initialize_driver(self) -> bool:
        """
        Initialize Selenium WebDriver
        
        Returns:
            True if successful, False otherwise
        """
        try:
            browser = self.config.get('browser', 'chrome').lower()
            headless = self.config.get('headless', False)
            
            if browser == 'chrome':
                options = webdriver.ChromeOptions()
                if headless:
                    options.add_argument('--headless')
                options.add_argument('--no-sandbox')
                options.add_argument('--disable-dev-shm-usage')
                options.add_argument('--disable-blink-features=AutomationControlled')
                options.add_experimental_option('excludeSwitches', ['enable-automation'])
                options.add_experimental_option('useAutomationExtension', False)
                
                # User agent to avoid detection
                options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
                
                self.driver = webdriver.Chrome(options=options)
                
            elif browser == 'firefox':
                options = webdriver.FirefoxOptions()
                if headless:
                    options.add_argument('--headless')
                self.driver = webdriver.Firefox(options=options)
                
            elif browser == 'edge':
                options = webdriver.EdgeOptions()
                if headless:
                    options.add_argument('--headless')
                self.driver = webdriver.Edge(options=options)
                
            else:
                self.logger.error(f"Unsupported browser: {browser}")
                return False
            
            self.driver.maximize_window()
            self.logger.info(f"WebDriver initialized successfully ({browser})")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize WebDriver: {e}")
            return False
    
    def login(self, username: str, password: str) -> bool:
        """
        Login to Twitter
        
        Args:
            username: Twitter username or email
            password: Twitter password
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.logger.info("Navigating to Twitter login page...")
            self.driver.get("https://twitter.com/i/flow/login")
            time.sleep(3)
            
            # Enter username/email
            self.logger.info("Entering username...")
            username_input = WebDriverWait(self.driver, self.wait_timeout).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 'input[autocomplete="username"]'))
            )
            username_input.send_keys(username)
            username_input.send_keys(Keys.RETURN)
            time.sleep(2)
            
            # Check if phone/email verification is needed (unusual login activity)
            try:
                verification_input = self.driver.find_element(By.CSS_SELECTOR, 'input[data-testid="ocfEnterTextTextInput"]')
                self.logger.warning("Twitter is asking for additional verification (phone/email)")
                self.logger.warning("Please handle this manually or provide the verification method in config")
                # This would need to be handled based on user setup
                return False
            except NoSuchElementException:
                pass
            
            # Enter password
            self.logger.info("Entering password...")
            password_input = WebDriverWait(self.driver, self.wait_timeout).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name="password"]'))
            )
            password_input.send_keys(password)
            password_input.send_keys(Keys.RETURN)
            time.sleep(3)
            
            # Verify login success by checking for home feed
            WebDriverWait(self.driver, self.wait_timeout).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="primaryColumn"]'))
            )
            
            self.logger.info("Login successful!")
            return True
            
        except TimeoutException:
            self.logger.error("Login timeout - elements not found")
            return False
        except Exception as e:
            self.logger.error(f"Login failed: {e}")
            return False
    
    def post_reply_with_image(self, tweet_url: str, image_path: str, comment_text: str = "") -> bool:
        """
        Post a reply to a tweet with an image
        
        Args:
            tweet_url: URL of the tweet to reply to
            image_path: Path to the image file
            comment_text: Optional text to include with the image
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.logger.info(f"Navigating to tweet: {tweet_url}")
            self.driver.get(tweet_url)
            time.sleep(3)
            
            # Wait for tweet to load
            WebDriverWait(self.driver, self.wait_timeout).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 'article[data-testid="tweet"]'))
            )
            
            # Find and click reply button
            self.logger.info("Clicking reply button...")
            reply_button = WebDriverWait(self.driver, self.wait_timeout).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="reply"]'))
            )
            reply_button.click()
            time.sleep(2)
            
            # Wait for reply compose box
            self.logger.info("Waiting for reply compose box...")
            compose_textbox = WebDriverWait(self.driver, self.wait_timeout).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="tweetTextarea_0"]'))
            )
            
            # Add text if provided
            if comment_text:
                self.logger.info(f"Adding comment text: {comment_text}")
                compose_textbox.send_keys(comment_text)
                time.sleep(1)
            
            # Upload image
            self.logger.info(f"Uploading image: {image_path}")
            image_input = self.driver.find_element(By.CSS_SELECTOR, 'input[data-testid="fileInput"]')
            image_input.send_keys(str(Path(image_path).absolute()))
            time.sleep(3)
            
            # Wait for image to upload
            self.logger.info("Waiting for image to upload...")
            WebDriverWait(self.driver, self.wait_timeout).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="attachments"]'))
            )
            time.sleep(2)
            
            # Click reply/tweet button
            self.logger.info("Clicking reply button...")
            tweet_button = WebDriverWait(self.driver, self.wait_timeout).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="tweetButton"]'))
            )
            tweet_button.click()
            time.sleep(3)
            
            self.logger.info("Reply posted successfully!")
            return True
            
        except TimeoutException:
            self.logger.error("Timeout while posting reply")
            return False
        except Exception as e:
            self.logger.error(f"Failed to post reply: {e}")
            return False
    
    def close(self):
        """Close the WebDriver"""
        if self.driver:
            try:
                self.driver.quit()
                self.logger.info("WebDriver closed")
            except Exception as e:
                self.logger.error(f"Error closing WebDriver: {e}")
