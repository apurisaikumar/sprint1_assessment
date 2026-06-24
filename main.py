from src.logger import LoggerManager

logger = LoggerManager.get_logger()

logger.info("Application Started")

logger.warning("This is a warning message")

logger.error("This is an error message")