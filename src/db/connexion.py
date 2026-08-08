"""
Ouvre/ferme proprement la connexion au serveur MySQL distant.
Utilise un context manager (with) et gere les erreurs reseau explicitement.
"""
import logging
from contextlib import contextmanager

import mysql.connector
from mysql.connector import errors as mysql_errors

from src.config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME

logger = logging.getLogger(__name__)


@contextmanager
def get_connexion():
    """
    Context manager pour ouvrir/fermer une connexion MySQL proprement.
    Usage:
        with get_connexion() as conn:
            cursor = conn.cursor()
            ...
    """
    connexion = None
    try:
        connexion = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            connection_timeout=10,
        )
        logger.info("Connexion MySQL etablie avec %s:%s", DB_HOST, DB_PORT)
        yield connexion

    except mysql_errors.InterfaceError as e:
        logger.error("Hote injoignable ou timeout reseau: %s", e)
        raise
    except mysql_errors.ProgrammingError as e:
        logger.error("Erreur d'acces (utilisateur/mot de passe/base incorrect): %s", e)
        raise
    except mysql_errors.DatabaseError as e:
        logger.error("Erreur base de donnees: %s", e)
        raise
    finally:
        if connexion is not None and connexion.is_connected():
            connexion.close()
            logger.info("Connexion MySQL fermee")


def tester_connexion():
    """Fonction utilitaire pour valider rapidement l'acces au serveur."""
    with get_connexion() as conn:
        print("Connexion reussie a la base:", DB_NAME)
        return conn.is_connected()

def recuperer_prospects_actifs_brut():
    """
    Requete paramétrée : recupere les prospects actifs depuis le serveur distant.
    Retourne une liste de tuples (id, nomPrenom, numeroTelephone1).
    """
    with get_connexion() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, nomPrenom, numeroTelephone1 FROM prospect WHERE active = %s",
            (True,),
        )
        resultats = cursor.fetchall()
        cursor.close()
        return resultats

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    tester_connexion()
    prospects = recuperer_prospects_actifs_brut()
    print(f"{len(prospects)} prospects actifs trouves:")
    for p in prospects:
        print(p)