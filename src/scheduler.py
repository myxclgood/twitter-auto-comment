"""
Scheduler Module
Manages periodic task scheduling for comment posting
"""
import logging
import time
from datetime import datetime
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.interval import IntervalTrigger
from src.comment_executor import CommentExecutor


class CommentScheduler:
    """Schedules and manages periodic comment posting"""
    
    def __init__(self, config: dict):
        """
        Initialize CommentScheduler
        
        Args:
            config: Configuration dictionary
        """
        self.logger = logging.getLogger("TwitterAutoComment.Scheduler")
        self.config = config
        self.scheduler = BlockingScheduler()
        self.executor = None
        self.run_count = 0
        self.success_count = 0
        self.failure_count = 0
        
    def _job_wrapper(self):
        """Wrapper for the scheduled job with error handling"""
        self.run_count += 1
        self.logger.info(f"Starting scheduled task #{self.run_count}")
        self.logger.info(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        try:
            # Re-initialize executor for each run to ensure fresh state
            if self.executor:
                self.executor.cleanup()
            
            self.executor = CommentExecutor(self.config)
            
            if not self.executor.initialize():
                self.logger.error("Failed to initialize executor")
                self.failure_count += 1
                return
            
            success = self.executor.execute_comment()
            
            if success:
                self.success_count += 1
                self.logger.info(f"Task #{self.run_count} completed successfully")
            else:
                self.failure_count += 1
                self.logger.error(f"Task #{self.run_count} failed")
                
        except Exception as e:
            self.failure_count += 1
            self.logger.error(f"Error in scheduled job: {e}", exc_info=True)
        finally:
            if self.executor:
                self.executor.cleanup()
            
            self.logger.info(f"Statistics - Total: {self.run_count}, Success: {self.success_count}, Failed: {self.failure_count}")
    
    def start(self):
        """Start the scheduler"""
        schedule_type = self.config.get('schedule_type', 'hourly')
        interval = self.config.get('schedule_interval', 1)
        run_immediately = self.config.get('run_immediately', True)
        
        self.logger.info(f"Configuring scheduler: {schedule_type}, interval: {interval}")
        
        # Configure the trigger based on schedule type
        if schedule_type == 'minute':
            trigger = IntervalTrigger(minutes=interval)
            self.logger.info(f"Scheduler will run every {interval} minute(s)")
        elif schedule_type == 'hourly':
            trigger = IntervalTrigger(hours=interval)
            self.logger.info(f"Scheduler will run every {interval} hour(s)")
        elif schedule_type == 'daily':
            trigger = IntervalTrigger(days=interval)
            self.logger.info(f"Scheduler will run every {interval} day(s)")
        else:
            self.logger.error(f"Unsupported schedule type: {schedule_type}")
            return
        
        # Add the job to scheduler
        self.scheduler.add_job(
            self._job_wrapper,
            trigger=trigger,
            id='comment_job',
            name='Twitter Comment Job',
            replace_existing=True
        )
        
        # Run immediately if configured
        if run_immediately:
            self.logger.info("Running task immediately on startup...")
            self._job_wrapper()
        
        # Start the scheduler
        self.logger.info("Scheduler started. Press Ctrl+C to stop.")
        self.logger.info("Waiting for next scheduled run...")
        
        try:
            self.scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            self.logger.info("Scheduler stopped by user")
            self.shutdown()
    
    def shutdown(self):
        """Shutdown the scheduler gracefully"""
        self.logger.info("Shutting down scheduler...")
        
        if self.executor:
            self.executor.cleanup()
        
        if self.scheduler.running:
            self.scheduler.shutdown(wait=False)
        
        self.logger.info(f"Final statistics - Total runs: {self.run_count}, Successful: {self.success_count}, Failed: {self.failure_count}")
        self.logger.info("Scheduler shut down successfully")
