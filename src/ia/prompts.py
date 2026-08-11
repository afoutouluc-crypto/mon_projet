"""
Construction dynamique du prompt a partir des donnees du prospect et de l'historique.
"""
from typing import Optional


def construire_prompt(prospect, service, historique: Optional[list] = None) -> str:
    """
    Assemble un prompt structure (systeme + contexte + instruction) pour l'IA.
    """
    historique = historique or []

    contexte_historique = ""
    if historique:
        derniers_echanges = "\n".join(
            f"- Message envoye: {h.get('messageEnvoye', '')} | "
            f"Reponse recue: {h.get('reponseRecue') or '(aucune reponse)'}"
            for h in historique[-3:]
        )
        contexte_historique = f"\nHistorique recent des echanges:\n{derniers_echanges}\n"
    else:
        contexte_historique = "\nAucun historique d'echange avec ce prospect.\n"

    prompt = f"""Tu es un assistant commercial pour l'entreprise proposant le service "{service.get('nomService', 'notre service')}".
Objectif du service: {service.get('objectif', 'non precise')}

Prospect: {prospect.nomPrenom}
{contexte_historique}
Instruction: Redige un message WhatsApp court (2-3 phrases maximum), professionnel et personnalise, pour relancer ou contacter ce prospect en lien avec le service ci-dessus. Ne mentionne pas que tu es une IA."""

    return prompt