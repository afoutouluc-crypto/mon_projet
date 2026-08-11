"""
Encapsule les appels au service d'IA (Claude, Anthropic).
"""
import logging
import anthropic

from src.config import IA_API_KEY

logger = logging.getLogger(__name__)

MODELE = "claude-sonnet-4-6"
MAX_TOKENS_REPONSE = 300


def generer_reponse_ia(prompt: str) -> str:
    """
    Appelle l'API IA avec le prompt fourni et retourne le texte genere.
    """
    try:
        client = anthropic.Anthropic(api_key=IA_API_KEY)
        message = client.messages.create(
            model=MODELE,
            max_tokens=MAX_TOKENS_REPONSE,
            messages=[{"role": "user", "content": prompt}],
        )
        texte = "".join(
            bloc.text for bloc in message.content if bloc.type == "text"
        )
        logger.info("Reponse IA generee (%d caracteres)", len(texte))
        return texte

    except anthropic.APITimeoutError:
        logger.error("Timeout lors de l'appel a l'API IA")
        raise
    except anthropic.AuthenticationError:
        logger.error("Cle API IA invalide")
        raise
    except anthropic.RateLimitError:
        logger.error("Quota IA depasse")
        raise
    except anthropic.APIError as e:
        logger.error("Erreur API IA: %s", e)
        raise


MOTS_INTERDITS = ["gratuit à 100%", "urgent", "cliquez ici", "投资"]
LONGUEUR_MAX = 500


def valider_reponse_ia(texte: str) -> bool:
    """
    Garde-fou : valide qu'une reponse generee par l'IA est envoyable.
    Rejette les reponses trop longues ou contenant des motifs interdits.
    """
    if not texte or not texte.strip():
        logger.warning("Reponse IA vide, rejetee.")
        return False

    if len(texte) > LONGUEUR_MAX:
        logger.warning("Reponse IA trop longue (%d caracteres), rejetee.", len(texte))
        return False

    texte_lower = texte.lower()
    for mot in MOTS_INTERDITS:
        if mot.lower() in texte_lower:
            logger.warning("Reponse IA contient un motif interdit: '%s', rejetee.", mot)
            return False

    return True


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    reponse = generer_reponse_ia("Bonjour, reponds en une phrase.")
    print(reponse)