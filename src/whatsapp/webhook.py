"""
Endpoint webhook simple qui recoit les reponses entrantes de WhatsApp.
"""
import logging
from flask import Flask, request, jsonify

from src.db.conversations_repo import enregistrer_echange

logger = logging.getLogger(__name__)
app = Flask(__name__)


@app.route("/webhook", methods=["POST"])
def recevoir_reponse():
    """
    Recoit une reponse entrante depuis WhatsApp et l'enregistre en base.
    Format simplifie attendu (a adapter selon la doc reelle de l'API fournie):
    {
        "prospect_id": 1,
        "numero": "22990000000",
        "message_envoye": "...",
        "reponse_recue": "..."
    }
    """
    data = request.get_json(silent=True)

    if not data:
        logger.warning("Webhook recu sans donnees JSON valides.")
        return jsonify({"error": "JSON invalide ou absent"}), 400

    try:
        prospect_id = data["prospect_id"]
        numero = data["numero"]
        message_envoye = data.get("message_envoye", "")
        reponse_recue = data.get("reponse_recue")

        nouvel_id = enregistrer_echange(
            prospect_id=prospect_id,
            numero=numero,
            message_envoye=message_envoye,
            reponse_recue=reponse_recue,
        )
        logger.info("Reponse enregistree via webhook (conversation id=%s)", nouvel_id)
        return jsonify({"status": "ok", "conversation_id": nouvel_id}), 200

    except KeyError as e:
        logger.error("Champ manquant dans le payload webhook: %s", e)
        return jsonify({"error": f"Champ manquant: {e}"}), 400
    except Exception as e:
        logger.error("Erreur lors du traitement du webhook: %s", e)
        return jsonify({"error": "Erreur interne"}), 500


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    app.run(port=5000, debug=True)