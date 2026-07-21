from loguru import logger

logger.add(
    "logs/edip.log",
    rotation="10 MB",
    retention="30 days",
)

logger.info("EDIP started")