"""
Requetes CRUD sur la table prospect.
"""
import logging
from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional

import mysql.connector
from mysql.connector import errors as mysql_errors

from src.db.connexion import get_connexion

logger = logging.getLogger(__name__)


@dataclass
class Prospect:
    id: int
    nomPrenom: str
    numeroTelephone1: str
    numeroTelephone2: Optional[str]
    serviceId: Optional[int]
    dateCreation: datetime
    active: bool


def recuperer_prospects_actifs() -> List[Prospect]:
    """
    Recupere tous les prospects actifs depuis le serveur distant.
    Retourne une liste d'objets Prospect (liste vide si aucun trouve).
    """
    try:
        with get_connexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, nomPrenom, numeroTelephone1, numeroTelephone2,
                       serviceId, dateCreation, active
                FROM prospect
                WHERE active = %s
                """,
                (True,),
            )
            lignes = cursor.fetchall()
            cursor.close()

            if not lignes:
                logger.warning("Aucun prospect actif trouve en base.")
                return []

            prospects = [
                Prospect(
                    id=ligne[0],
                    nomPrenom=ligne[1],
                    numeroTelephone1=ligne[2],
                    numeroTelephone2=ligne[3],
                    serviceId=ligne[4],
                    dateCreation=ligne[5],
                    active=bool(ligne[6]),
                )
                for ligne in lignes
            ]
            logger.info("%d prospects actifs recuperes.", len(prospects))
            return prospects

    except mysql_errors.Error as e:
        logger.error("Erreur lors de la recuperation des prospects: %s", e)
        raise


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    prospects = recuperer_prospects_actifs()
    for p in prospects:
        print(p)
        