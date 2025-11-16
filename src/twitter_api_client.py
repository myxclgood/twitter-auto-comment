"""
Twitter API Client Module
Handles Twitter API interactions for posting comments with images
"""
import logging
import tweepy
from typing import Dict, Any, Optional


class TwitterAPIClient:
    """Client for interacting with Twitter API v2"""
    
    def __init__(self, credentials: Dict[str, str]):
        """
        Initialize Twitter API client
        
        Args:
            credentials: Dictionary containing API credentials
        """
        self.logger = logging.getLogger("TwitterAutoComment.APIClient")
        self.credentials = credentials
        self.client = None
        self.api = None
        
    def authenticate(self) -> bool:
        """
        Authenticate with Twitter API
        
        Returns:
            True if authentication successful, False otherwise
        """
        try:
            # OAuth 1.0a User Context authentication
            auth = tweepy.OAuthHandler(
                self.credentials['api_key'],
                self.credentials['api_secret']
            )
            auth.set_access_token(
                self.credentials['access_token'],
                self.credentials['access_token_secret']
            )
            
            # API v1.1 for media upload
            self.api = tweepy.API(auth)
            
            # API v2 client for posting tweets
            self.client = tweepy.Client(
                consumer_key=self.credentials['api_key'],
                consumer_secret=self.credentials['api_secret'],
                access_token=self.credentials['access_token'],
                access_token_secret=self.credentials['access_token_secret']
            )
            
            # Verify credentials
            self.api.verify_credentials()
            self.logger.info("Twitter API authentication successful")
            return True
            
        except Exception as e:
            self.logger.error(f"Twitter API authentication failed: {e}")
            return False
    
    def post_reply_with_image(self, tweet_id: str, image_path: str, comment_text: str = "") -> bool:
        """
        Post a reply to a tweet with an image
        
        Args:
            tweet_id: ID of the tweet to reply to
            image_path: Path to the image file
            comment_text: Optional text to include with the image
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.logger.info(f"Uploading image: {image_path}")
            
            # Upload media using API v1.1
            media = self.api.media_upload(filename=image_path)
            media_id = media.media_id
            
            self.logger.info(f"Image uploaded successfully, media_id: {media_id}")
            
            # Post reply with media using API v2
            self.logger.info(f"Posting reply to tweet ID: {tweet_id}")
            response = self.client.create_tweet(
                text=comment_text if comment_text else " ",  # Space if no text provided
                media_ids=[media_id],
                in_reply_to_tweet_id=tweet_id
            )
            
            self.logger.info(f"Reply posted successfully! Tweet ID: {response.data['id']}")
            return True
            
        except tweepy.TweepyException as e:
            self.logger.error(f"Twitter API error while posting reply: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Unexpected error while posting reply: {e}")
            return False
    
    def extract_tweet_id(self, tweet_url: str) -> Optional[str]:
        """
        Extract tweet ID from Twitter URL
        
        Args:
            tweet_url: Full Twitter URL
            
        Returns:
            Tweet ID or None if extraction fails
        """
        try:
            # Expected format: https://twitter.com/username/status/1234567890
            # or: https://x.com/username/status/1234567890
            parts = tweet_url.rstrip('/').split('/')
            
            if 'status' in parts:
                status_index = parts.index('status')
                if status_index + 1 < len(parts):
                    tweet_id = parts[status_index + 1].split('?')[0]  # Remove query parameters
                    self.logger.debug(f"Extracted tweet ID: {tweet_id}")
                    return tweet_id
            
            self.logger.error(f"Could not extract tweet ID from URL: {tweet_url}")
            return None
            
        except Exception as e:
            self.logger.error(f"Error extracting tweet ID: {e}")
            return None
