"""
Assemble tout : recuperation prospects -> decision -> generation IA -> envoi -> enregistrement.
C'est le point d'entree logique du script quotidien.
"""
from src.logs.logger import configurer_logger
from src.db.prospects_repo import recuperer_prospects_actifs
from src.metier.selection_prospects import filtrer_prospects_a_contacter
from src.db.conversations_repo import decider_action, enregistrer_echange
from src.ia.client_ia import generer_reponse_ia, valider_reponse_ia
from src.ia.prompts import construire_prompt
from src.whatsapp.client import envoyer_message

logger = configurer_logger()


def executer_cycle_quotidien():
    """
    Execute le cycle complet : identifie qui contacter, genere et envoie les messages.
    """
    logger.info("=== Debut du cycle quotidien ===")

    try:
        prospects = recuperer_prospects_actifs()
    except Exception as e:
        logger.error("Echec critique: impossible de recuperer les prospects: %s", e)
        return

    a_traiter = filtrer_prospects_a_contacter(prospects)
    logger.info("%d prospects a traiter aujourd'hui.", len(a_traiter))

    for item in a_traiter:
        prospect = item["prospect"]
        numero = item["numero_a_utiliser"]

        try:
            action = decider_action(prospect)

            if action == "AUCUNE_ACTION":
                continue

            service = {"nomService": "notre service", "objectif": "vente/relance"}
            prompt = construire_prompt(prospect, service, historique=None)
            reponse_ia = generer_reponse_ia(prompt)

            if not valider_reponse_ia(reponse_ia):
                logger.warning("Message IA rejete pour %s, action ignoree.", prospect.nomPrenom)
                continue

            envoyer_message(numero, reponse_ia)
            enregistrer_echange(
                prospect_id=prospect.id,
                numero=numero,
                message_envoye=reponse_ia,
            )
            logger.info("Prospect %s traite avec succes (action=%s).", prospect.nomPrenom, action)

        except Exception as e:
            logger.error("Erreur lors du traitement du prospect %s: %s", prospect.nomPrenom, e)
            continue

    logger.info("=== Fin du cycle quotidien ===")


if __name__ == "__main__":
    executer_cycle_quotidien()