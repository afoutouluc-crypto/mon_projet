"""
Tests pour l'envoi de messages WhatsApp (Phase 6).
Utilise pytest-mock pour simuler les reponses de l'API sans requete reseau reelle.
"""
import pytest
import requests

from src.whatsapp.client import envoyer_message


def test_envoyer_message_succes(mocker):
    """Verifie qu'un envoi reussi retourne bien le JSON de reponse."""
    mock_response = mocker.Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"messages": [{"id": "wamid.123"}]}
    mock_response.raise_for_status.return_value = None

    mocker.patch("requests.post", return_value=mock_response)

    resultat = envoyer_message("22990000000", "Bonjour, ceci est un test")
    assert resultat == {"messages": [{"id": "wamid.123"}]}


def test_envoyer_message_erreur_http(mocker):
    """Verifie qu'une erreur HTTP (ex: numero invalide) est bien propagee."""
    mock_response = mocker.Mock()
    mock_response.status_code = 400
    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
        response=mock_response
    )

    mocker.patch("requests.post", return_value=mock_response)

    with pytest.raises(requests.exceptions.HTTPError):
        envoyer_message("numero_invalide", "Test")


def test_envoyer_message_timeout(mocker):
    """Verifie qu'un timeout reseau est bien propage."""
    mocker.patch("requests.post", side_effect=requests.exceptions.Timeout())

    with pytest.raises(requests.exceptions.Timeout):
        envoyer_message("22990000000", "Test")