"""
Tests pour la logique de relance (Phase 5).
Utilise unittest.mock pour simuler dernier_echange sans toucher la vraie base.
"""
from datetime import datetime, timedelta
from unittest.mock import patch

from src.db.conversations_repo import delai_depasse, decider_action
from src.db.prospects_repo import Prospect


def _make_prospect(id=1):
    return Prospect(
        id=id,
        nomPrenom="Test Prospect",
        numeroTelephone1="22990000000",
        numeroTelephone2=None,
        serviceId=1,
        dateCreation=datetime.now(),
        active=True,
    )


# --- Tests de delai_depasse (logique pure, pas besoin de mock) ---

def test_delai_depasse_aucun_historique():
    assert delai_depasse(None, seuil_jours=3) is False


def test_delai_depasse_historique_recent():
    date_recente = datetime.now() - timedelta(days=1)
    assert delai_depasse(date_recente, seuil_jours=3) is False


def test_delai_depasse_historique_ancien():
    date_ancienne = datetime.now() - timedelta(days=5)
    assert delai_depasse(date_ancienne, seuil_jours=3) is True


# --- Tests de decider_action (avec mock de dernier_echange) ---

@patch("src.db.conversations_repo.dernier_echange")
def test_decider_action_aucun_historique(mock_dernier_echange):
    mock_dernier_echange.return_value = None
    prospect = _make_prospect()
    assert decider_action(prospect) == "PREMIER_CONTACT"


@patch("src.db.conversations_repo.dernier_echange")
def test_decider_action_historique_recent(mock_dernier_echange):
    mock_dernier_echange.return_value = datetime.now() - timedelta(days=1)
    prospect = _make_prospect()
    assert decider_action(prospect) == "AUCUNE_ACTION"


@patch("src.db.conversations_repo.dernier_echange")
def test_decider_action_historique_ancien(mock_dernier_echange):
    mock_dernier_echange.return_value = datetime.now() - timedelta(days=5)
    prospect = _make_prospect()
    assert decider_action(prospect) == "RELANCE"