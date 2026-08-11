"""
Encapsule les appels a l'API WhatsApp (format Meta WhatsApp Cloud API).
"""
import logging
import requests

from src.config import WHATSAPP_API_URL, WHATSAPP_TOKEN

logger = logging.getLogger(__name__)


def envoyer_message(numero: str, texte: str) -> dict:
    """
    Envoie un message WhatsApp au numero donne.
    Retourne la reponse JSON de l'API en cas de succes.
    Leve une exception en cas d'erreur reseau ou HTTP.
    """
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json",
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": numero,
        "type": "text",
        "text": {"body": texte},
    }

    try:
        response = requests.post(
            WHATSAPP_API_URL,
            headers=headers,
            json=payload,
            timeout=10,
        )
        response.raise_for_status()
        logger.info("Message envoye avec succes a %s", numero)
        return response.json()

    except requests.exceptions.Timeout:
        logger.error("Timeout lors de l'envoi du message a %s", numero)
        raise
    except requests.exceptions.HTTPError as e:
        status = e.response.status_code if e.response is not None else "?"
        logger.error("Erreur HTTP %s lors de l'envoi a %s: %s", status, numero, e)
        raise
    except requests.exceptions.RequestException as e:
        logger.error("Erreur reseau lors de l'envoi a %s: %s", numero, e)
        raise