import logging
from os import environ

logger = logging.getLogger(__name__)
logger.setLevel(environ.get("LOG_LEVEL", "INFO").upper())
handler = logging.StreamHandler()
formatter = logging.Formatter(f"{' ' * 6}%(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)
