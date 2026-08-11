"""
Tests pour le client IA (Phase 7).
Utilise pytest-mock pour simuler les reponses de l'API Anthropic
sans requete reseau reelle ni vraie cle API.
"""
import pytest
import anthropic

from src.ia.client_ia import generer_reponse_ia, valider_reponse_ia
from src.ia.prompts import construire_prompt


# --- Tests de generer_reponse_ia (avec mock du client Anthropic) ---

def test_generer_reponse_ia_succes(mocker):
    """Verifie qu'une reponse IA reussie est bien extraite et retournee."""
    mock_bloc = mocker.Mock()
    mock_bloc.type = "text"
    mock_bloc.text = "Bonjour, voici une reponse generee par l'IA."

    mock_message = mocker.Mock()
    mock_message.content = [mock_bloc]

    mock_client = mocker.Mock()
    mock_client.messages.create.return_value = mock_message

    mocker.patch("anthropic.Anthropic", return_value=mock_client)

    resultat = generer_reponse_ia("Bonjour, reponds en une phrase.")
    assert resultat == "Bonjour, voici une reponse generee par l'IA."


def test_generer_reponse_ia_cle_invalide(mocker):
    """Verifie qu'une cle API invalide leve bien une AuthenticationError."""
    mock_client = mocker.Mock()
    mock_client.messages.create.side_effect = anthropic.AuthenticationError(
        message="cle invalide", response=mocker.Mock(status_code=401), body=None
    )
    mocker.patch("anthropic.Anthropic", return_value=mock_client)

    with pytest.raises(anthropic.AuthenticationError):
        generer_reponse_ia("Test")


# --- Tests de valider_reponse_ia (garde-fou, logique pure) ---

def test_valider_reponse_correcte():
    assert valider_reponse_ia("Bonjour, voici un message correct.") is True


def test_valider_reponse_vide():
    assert valider_reponse_ia("") is False
    assert valider_reponse_ia("   ") is False


def test_valider_reponse_trop_longue():
    texte_long = "a" * 501
    assert valider_reponse_ia(texte_long) is False


def test_valider_reponse_mot_interdit():
    assert valider_reponse_ia("Offre gratuit à 100% incroyable !") is False


# --- Test de construire_prompt (logique pure) ---

def test_construire_prompt_contient_infos_cles():
    prospect = type("P", (), {"nomPrenom": "Jean Dupont"})()
    service = {"nomService": "Formation", "objectif": "Vente de formations"}

    prompt = construire_prompt(prospect, service, historique=None)

    assert "Jean Dupont" in prompt
    assert "Formation" in prompt
    assert "Aucun historique" in prompt