"""
Configure un logger avec rotation de fichiers pour toute l'application.
"""
import logging
from logging.handlers import RotatingFileHandler
import os

LOG_DIR = os.path.join(os.path.dirname(__file__))
LOG_FILE = os.path.join(LOG_DIR, "app.log")


def configurer_logger(nom: str = "prospects_app") -> logging.Logger:
    """
    Configure et retourne un logger avec rotation de fichiers.
    - Fichier de log tournant (max 1 Mo, 3 fichiers de sauvegarde)
    - Niveaux INFO/WARNING/ERROR
    - Sortie simultanee console + fichier
    """
    logger = logging.getLogger(nom)
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    formatteur = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    handler_fichier = RotatingFileHandler(
        LOG_FILE, maxBytes=1_000_000, backupCount=3, encoding="utf-8"
    )
    handler_fichier.setFormatter(formatteur)
    handler_fichier.setLevel(logging.INFO)

    handler_console = logging.StreamHandler()
    handler_console.setFormatter(formatteur)
    handler_console.setLevel(logging.INFO)

    logger.addHandler(handler_fichier)
    logger.addHandler(handler_console)

    return logger