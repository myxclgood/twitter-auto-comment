"""
Comment Executor Module
Orchestrates the comment posting logic
"""
import logging
from typing import Dict, Any
from src.twitter_api_client import TwitterAPIClient
from src.twitter_selenium_client import TwitterSeleniumClient


class CommentExecutor:
    """Executes comment posting to Twitter"""
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize CommentExecutor
        
        Args:
            config: Configuration dictionary
        """
        self.logger = logging.getLogger("TwitterAutoComment.Executor")
        self.config = config
        self.automation_method = config.get('automation_method', 'selenium')
        self.client = None
        
    def initialize(self) -> bool:
        """
        Initialize the appropriate Twitter client
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if self.automation_method == 'api':
                self.logger.info("Initializing Twitter API client...")
                credentials = self.config.get('twitter_credentials', {})
                
                if not all(k in credentials for k in ['api_key', 'api_secret', 'access_token', 'access_token_secret']):
                    self.logger.error("Missing Twitter API credentials in config")
                    return False
                
                self.client = TwitterAPIClient(credentials)
                return self.client.authenticate()
                
            elif self.automation_method == 'selenium':
                self.logger.info("Initializing Selenium client...")
                self.client = TwitterSeleniumClient(self.config)
                
                if not self.client.initialize_driver():
                    return False
                
                # Login to Twitter
                credentials = self.config.get('twitter_credentials', {})
                username = credentials.get('username')
                password = credentials.get('password')
                
                if not username or not password:
                    self.logger.error("Missing Twitter username/password in config")
                    return False
                
                return self.client.login(username, password)
                
            else:
                self.logger.error(f"Unsupported automation method: {self.automation_method}")
                return False
                
        except Exception as e:
            self.logger.error(f"Failed to initialize client: {e}")
            return False
    
    def execute_comment(self) -> bool:
        """
        Execute the comment posting
        
        Returns:
            True if successful, False otherwise
        """
        try:
            tweet_url = self.config['tweet_url']
            image_path = self.config['image_path']
            comment_text = self.config.get('comment_text', '')
            
            self.logger.info("=" * 50)
            self.logger.info("Executing comment task")
            self.logger.info(f"Tweet URL: {tweet_url}")
            self.logger.info(f"Image: {image_path}")
            self.logger.info(f"Comment text: {comment_text if comment_text else '(no text)'}")
            
            if self.automation_method == 'api':
                # Extract tweet ID from URL
                tweet_id = self.client.extract_tweet_id(tweet_url)
                if not tweet_id:
                    self.logger.error("Failed to extract tweet ID from URL")
                    return False
                
                success = self.client.post_reply_with_image(tweet_id, image_path, comment_text)
                
            elif self.automation_method == 'selenium':
                success = self.client.post_reply_with_image(tweet_url, image_path, comment_text)
                
            else:
                success = False
            
            if success:
                self.logger.info("Comment posted successfully!")
            else:
                self.logger.error("Failed to post comment")
                
            self.logger.info("=" * 50)
            return success
            
        except Exception as e:
            self.logger.error(f"Error executing comment: {e}", exc_info=True)
            return False
    
    def cleanup(self):
        """Cleanup resources"""
        try:
            if self.client and hasattr(self.client, 'close'):
                self.client.close()
        except Exception as e:
            self.logger.error(f"Error during cleanup: {e}")
