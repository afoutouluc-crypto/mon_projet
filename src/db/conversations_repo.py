"""
Requetes CRUD sur la table conversation.
Logique metier de relance selon l'historique des echanges.
"""
import logging
from datetime import datetime, timedelta
from typing import Optional

from mysql.connector import errors as mysql_errors

from src.db.connexion import get_connexion
from src.db.prospects_repo import Prospect

logger = logging.getLogger(__name__)


def dernier_echange(prospect_id: int) -> Optional[datetime]:
    """
    Retourne la date du dernier message envoye a ce prospect, ou None
    si aucun historique n'existe.
    """
    try:
        with get_connexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT dateMessage FROM conversation
                WHERE prospectId = %s
                ORDER BY dateMessage DESC
                LIMIT 1
                """,
                (prospect_id,),
            )
            ligne = cursor.fetchone()
            cursor.close()
            return ligne[0] if ligne else None
    except mysql_errors.Error as e:
        logger.error("Erreur lors de la recherche du dernier echange: %s", e)
        raise


def delai_depasse(derniere_date: Optional[datetime], seuil_jours: int = 3) -> bool:
    """
    Retourne True si le delai depuis derniere_date depasse seuil_jours.
    Si derniere_date est None, retourne False (pas de delai a evaluer).
    """
    if derniere_date is None:
        return False
    return datetime.now() - derniere_date > timedelta(days=seuil_jours)


def decider_action(prospect: Prospect, seuil_jours: int = 3) -> str:
    """
    Determine l'action a mener pour un prospect donne:
    - PREMIER_CONTACT si aucun historique
    - RELANCE si le delai est depasse
    - AUCUNE_ACTION sinon
    """
    derniere_date = dernier_echange(prospect.id)

    if derniere_date is None:
        return "PREMIER_CONTACT"

    if delai_depasse(derniere_date, seuil_jours):
        return "RELANCE"

    return "AUCUNE_ACTION"


def enregistrer_echange(
    prospect_id: int,
    numero: str,
    message_envoye: str,
    reponse_recue: Optional[str] = None,
) -> int:
    """
    Enregistre un nouvel echange (message envoye) en base.
    Retourne l'id de la conversation creee.
    """
    try:
        with get_connexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO conversation (prospectId, numero, messageEnvoye, reponseRecue)
                VALUES (%s, %s, %s, %s)
                """,
                (prospect_id, numero, message_envoye, reponse_recue),
            )
            conn.commit()
            nouvel_id = cursor.lastrowid
            cursor.close()
            logger.info("Echange enregistre (id=%s) pour prospect %s", nouvel_id, prospect_id)
            return nouvel_id
    except mysql_errors.Error as e:
        logger.error("Erreur lors de l'enregistrement de l'echange: %s", e)
        raise