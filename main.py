"""
Twitter Auto-Comment System
Main entry point for the application
"""
import sys
import logging
from pathlib import Path
from src.config_loader import ConfigLoader
from src.scheduler import CommentScheduler
from src.logger_setup import setup_logger


def main():
    """Main function to start the Twitter auto-comment system"""
    # Setup logger
    logger = setup_logger()
    logger.info("=" * 50)
    logger.info("Twitter Auto-Comment System Starting")
    logger.info("=" * 50)
    
    try:
        # Load configuration
        config_loader = ConfigLoader()
        config = config_loader.load_config()
        
        logger.info(f"Configuration loaded successfully")
        logger.info(f"Tweet URL: {config.get('tweet_url', 'Not specified')}")
        logger.info(f"Schedule Type: {config.get('schedule_type', 'Not specified')}")
        
        # Validate configuration
        if not config.get('tweet_url'):
            logger.error("Tweet URL is not specified in config.json")
            sys.exit(1)
            
        if not config.get('image_path'):
            logger.error("Image path is not specified in config.json")
            sys.exit(1)
            
        # Check if image exists
        image_path = Path(config['image_path'])
        if not image_path.exists():
            logger.error(f"Image file not found: {config['image_path']}")
            sys.exit(1)
        
        # Initialize and start scheduler
        scheduler = CommentScheduler(config)
        scheduler.start()
        
    except FileNotFoundError as e:
        logger.error(f"Configuration file not found: {e}")
        logger.error("Please create a config.json file. See config.example.json for reference.")
        sys.exit(1)
    except KeyboardInterrupt:
        logger.info("\nReceived keyboard interrupt. Shutting down gracefully...")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
