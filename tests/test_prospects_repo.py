"""
Tests pour la logique de filtrage des prospects (Phase 4).
Utilise des objets Prospect construits manuellement (pas besoin de vraie base ici,
selection_prospects.py est de la logique pure Python).
"""
from datetime import datetime
from src.db.prospects_repo import Prospect
from src.metier.selection_prospects import filtrer_prospects_a_contacter


def _make_prospect(id, numero1, numero2=None, active=True):
    return Prospect(
        id=id,
        nomPrenom=f"Test {id}",
        numeroTelephone1=numero1,
        numeroTelephone2=numero2,
        serviceId=1,
        dateCreation=datetime.now(),
        active=active,
    )


def test_filtrer_avec_numero1_present():
    prospects = [_make_prospect(1, "22990000001")]
    resultat = filtrer_prospects_a_contacter(prospects)
    assert len(resultat) == 1
    assert resultat[0]["numero_a_utiliser"] == "22990000001"


def test_filtrer_utilise_numero2_si_numero1_absent():
    prospects = [_make_prospect(2, None, "22990000002")]
    resultat = filtrer_prospects_a_contacter(prospects)
    assert len(resultat) == 1
    assert resultat[0]["numero_a_utiliser"] == "22990000002"


def test_filtrer_exclut_si_aucun_numero():
    prospects = [_make_prospect(3, None, None)]
    resultat = filtrer_prospects_a_contacter(prospects)
    assert len(resultat) == 0


def test_filtrer_liste_vide():
    resultat = filtrer_prospects_a_contacter([])
    assert resultat == []