"""
Determine qui contacter aujourd'hui.
Logique pure Python, sans dependance externe.
"""
from typing import List, Dict, Optional

from src.db.prospects_repo import Prospect


def filtrer_prospects_a_contacter(
    prospects: List[Prospect],
    conversations: Optional[Dict[int, list]] = None,
) -> List[Dict]:
    """
    Isole les numeros exploitables pour chaque prospect actif :
    numero 1 en priorite, numero 2 en secours si le 1 est absent.

    :param prospects: liste de Prospect actifs
    :param conversations: dict optionnel {prospect_id: [conversations]} pour usage futur (Phase 5)
    :return: liste de dicts {"prospect": Prospect, "numero_a_utiliser": str}
    """
    resultat = []
    for p in prospects:
        numero = p.numeroTelephone1 or p.numeroTelephone2
        if not numero:
            continue
        resultat.append({"prospect": p, "numero_a_utiliser": numero})
    return resultat


if __name__ == "__main__":
    import logging
    from src.db.prospects_repo import recuperer_prospects_actifs

    logging.basicConfig(level=logging.INFO)
    prospects = recuperer_prospects_actifs()
    a_contacter = filtrer_prospects_a_contacter(prospects)
    print(f"{len(a_contacter)} prospects a contacter:")
    for item in a_contacter:
        print(item["prospect"].nomPrenom, "->", item["numero_a_utiliser"])