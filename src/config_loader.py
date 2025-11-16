"""
Configuration Loader Module
Loads and validates configuration from config.json
"""
import json
import os
from pathlib import Path
from typing import Dict, Any


class ConfigLoader:
    """Loads and manages configuration settings"""
    
    def __init__(self, config_path: str = "config.json"):
        """
        Initialize ConfigLoader
        
        Args:
            config_path: Path to the configuration file
        """
        self.config_path = Path(config_path)
        
    def load_config(self) -> Dict[str, Any]:
        """
        Load configuration from JSON file
        
        Returns:
            Dictionary containing configuration settings
            
        Raises:
            FileNotFoundError: If config file doesn't exist
            json.JSONDecodeError: If config file is invalid JSON
        """
        if not self.config_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {self.config_path}")
            
        with open(self.config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
            
        # Set defaults
        config.setdefault('schedule_type', 'hourly')
        config.setdefault('schedule_interval', 1)
        config.setdefault('automation_method', 'selenium')
        config.setdefault('browser', 'chrome')
        config.setdefault('headless', False)
        config.setdefault('wait_timeout', 30)
        config.setdefault('comment_text', '')
        
        return config
    
    def validate_config(self, config: Dict[str, Any]) -> bool:
        """
        Validate configuration settings
        
        Args:
            config: Configuration dictionary
            
        Returns:
            True if valid, False otherwise
        """
        required_fields = ['tweet_url', 'image_path']
        
        for field in required_fields:
            if field not in config or not config[field]:
                return False
                
        if config.get('automation_method') == 'api':
            api_required = ['api_key', 'api_secret', 'access_token', 'access_token_secret']
            for field in api_required:
                if field not in config.get('twitter_credentials', {}) or not config['twitter_credentials'][field]:
                    return False
                    
        return True
